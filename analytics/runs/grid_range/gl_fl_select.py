"""
Grid-Range M (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §4, §5·0): кэш признаков и меток по парам, аудит масштаба
`grid_geometry`, скрин меток под маской (логика `screen_v2`), отбор признаков P под каждую голову, hold-out 2025.
Порт `analytics/runs/mr_range/ml_fl_select.py` с метками `analytics.signals.grid_labels` (одна формула для лаборатории, стенда, экспорта).

Кэш: признаки пула MR (`pool_features_mr_2h.json` = MR `pool_features_2h.json`, колонки — из кэша MR `cache_2h`, read-only) +
`grid_geometry__*` (42, `feature_lab.features.grid_geometry`) + метки `y_<голова>` + маски сетапов `m_<носитель>[_l|_s]`, `m_any[_l|_s]` +
популяция `m_dp` (все признаки пула конечны) + правила `ref_*` (`grid_labels.ref_columns`) + якоря тавтологии `a_*`.
Метки, маски и geometry считаются по ПОЛНЫМ свечам пары, затем выравниваются на даты кэша MR.

Маски выборки головы (ось блока Б): база ∈ {any (b, объединение носителей — по умолчанию), g / k1 / ... (a, сетап носителя), gw (c, широкий),
all (d, рынок)}; сторона — по голове: mae / hold → лонг-сетапы (`_l`), maes / holds → шорт-сетапы (`_s`), ext → обе; rg / dg — сетап своего
носителя (обе стороны, метка только там).

    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_fl_select.py cache  --workers 2
    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_fl_select.py audit
    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_fl_select.py screen --heads mae_8 hold_8 ...
    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_fl_select.py select --heads ... [--mask any|gw|g|all] [--other-frac 0.1]
    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_fl_select.py unionm --heads ... [--mask ...] [--other-frac ...]
Выход: out/ml_pool/ (cache_2h/<пара>.feather, pool_features_2h.json, scale_audit_geo.csv, screen_2h.csv, sel_2h/<голова>__<тег>.json, sets_2h.json).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from multiprocessing import Pool
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from analytics.signals import grid_labels as gl  # noqa: E402

OUT = "/home/dev/trade/analytics/runs/grid_range/out/ml_pool"
MR_CACHE = "/home/dev/trade/analytics/runs/mr_range/out/ml_pool/cache_2h"
USERDATA = "/home/dev/trade/user-data-ai"
TF = "2h"
CACHE = f"cache_{TF}"              # каталог кэша; --phase 1 → cache_2h_p1 (блок Г: свечи 2h из 1h со сдвигом 1 ч, признаки MR пересчитаны)
MR_GROUPS = ["regime_ext", "volatility", "momentum", "trend", "changepoint", "time_features", "microstructure", "mr_geometry"]
PAIRS_ALL = ("1000SHIB 1INCH AAVE ADA ARPA ATOM AVAX BAND BCH BNB BTC DASH DOGE DOT EGLD ENJ ETH FIL HBAR IOTA LINK LTC NEAR OP "
             "POL QTUM SOL SUI SUSHI TAO TRX UNI XLM XMR XRP ZEC").split()
GEO = "grid_geometry__"
H_GRID = (5, 8, 13, 24)
HEADS_MARKET = ([f"mae_{h}" for h in H_GRID] + [f"maes_{h}" for h in H_GRID] + [f"hold_{h}" for h in H_GRID] + [f"holds_{h}" for h in H_GRID]
                + ["ext_3", "ext_6", "ext_9", "ext_12"])        # ext_3 / ext_9 — итерация 7 (14.10, решение пользователя)
HEADS_OUTCOME = [f"{p}_{k}" for p in ("rg", "dg") for k in gl.CARRIERS_2H]
HEADS_ALL = HEADS_MARKET + HEADS_OUTCOME
SEL_CFG = {"max_nan_ratio": 0.3, "corr_threshold": 0.9, "mi_top_n": 60, "perm_repeats": 5, "perm_splits": 3, "perm_min_samples": 300,
           "final_top_n": 15, "vif_filter": True, "vif_threshold": 10.0, "vif_min_features": 4, "compute_vif": True}
SEL_START, SEL_END, HOLD_END = "2022-01-01", "2025-01-01", "2026-01-01"
OTHER_FRAC = 0.10
ALL_FRAC = 0.30                    # маска (d) «рынок»: доля всех баров (36 пар × 3 года ≈ 470 тыс. → ≤ 150 тыс. строк)
SEED_SAMPLE = 7
SCALE_RATIO = 20.0
AUDIT_PAIRS = ["BTC", "1000SHIB", "DOGE", "ZEC", "TRX", "ETH"]
ANCHOR_H = (5, 8, 13, 24, 12, 48, 6, 18)          # 6 / 18 — горизонты ext_3 / ext_9 (2·O), итерация 7


def is_outcome(head: str) -> bool:
    return head.startswith(("rg_", "dg_"))


def carrier_of(head: str) -> str:
    return head[3:]


def head_side(head: str) -> int:
    """+1 — лонг-голова (mae / hold), −1 — шорт (maes / holds), 0 — обе стороны (ext, rg, dg)."""
    if head.startswith(("maes_", "holds_")):
        return -1
    if head.startswith(("mae_", "hold_")):
        return 1
    return 0


def head_horizon(head: str) -> int:
    """Горизонт метки в барах ТФ (зазор train → test, якорь past_ret_H, purge обучения)."""
    if is_outcome(head):
        return int(gl.CARRIERS[carrier_of(head)]["exec"]["hb"]) // int(TF[:-1])
    kind, _, par = head.partition("_")
    return int(par) * (2 if kind == "ext" else 1)


def head_mask_col(head: str, mask: Optional[str] = None) -> str:
    """Колонка маски выборки: rg / dg — сетап своего носителя; рыночные — m_<база>[_l|_s] по стороне головы (база по умолчанию any)."""
    if is_outcome(head):
        return f"m_{carrier_of(head)}"
    base = mask or "any"
    if base == "all":
        return "m_all"
    s = head_side(head)
    return f"m_{base}" + ("_l" if s > 0 else "_s" if s < 0 else "")


def who_tag(mask: Optional[str], other_frac: float) -> str:
    """Имя набора: P (маска any + 10 % прочих) или P@<база>[+o<доля %>]."""
    if not mask or (mask == "any" and abs(other_frac - OTHER_FRAC) < 1e-9):
        return "P"
    return f"P@{mask}" + ("" if other_frac == 0 or mask == "all" else f"+o{int(round(100 * other_frac))}")


def head_ref_col(head: str) -> str:
    if is_outcome(head):
        return f"ref_{head}"
    kind, _, par = head.partition("_")
    if kind in ("mae", "maes"):
        return "ref_mae"
    if kind == "hold":
        return "ref_hold"
    if kind == "holds":
        return "ref_holds"
    return f"ref_ext_{par}"


# ----------------------------------------------------------------------------------------------
# Кэш
# ----------------------------------------------------------------------------------------------
def mr_pool_features() -> List[str]:
    return json.load(open(os.path.join(OUT, "pool_features_mr_2h.json")))["keep"]


def pool_features() -> List[str]:
    return json.load(open(os.path.join(OUT, f"pool_features_{TF}.json")))["keep"]


def phase_candles(pair: str, phase_h: int) -> pd.DataFrame:
    """Свечи ТФ из 1h со сдвигом начала бара на phase_h часов (полные бары) — та же функция, что у стенда (`grid_stand.resample_tf`)."""
    import grid_stand as gs
    h1 = gs._read(f"{USERDATA}/data/binance/futures/{pair}_USDT_USDT-1h-futures.feather")
    out = gs.resample_tf(h1, TF, phase_h)
    out = out.set_index(pd.DatetimeIndex(pd.to_datetime(out["date"], utc=True))).drop(columns=["date"])
    out.index.name = "date"
    return out[["open", "high", "low", "close", "volume"]]


def anchor_cols(df: pd.DataFrame) -> Dict[str, pd.Series]:
    """Якоря тавтологии скрина (`screen_v2._anchors`, как MR) по свечам пары: ранг волатильности 200, ATR %, позиция в баре, прошлая доходность за H."""
    h_, l_, c_ = df["high"], df["low"], df["close"]
    tr = pd.concat([h_ - l_, (h_ - c_.shift(1)).abs(), (l_ - c_.shift(1)).abs()], axis=1).max(axis=1)
    atr = tr.rolling(14).mean().replace(0, np.nan)
    hl14 = ((h_ - l_) / c_).rolling(14).mean()
    anc = {"a_vol_pct_200": hl14.rolling(200, min_periods=100).rank(pct=True), "a_atr_pct": atr / c_,
           "a_c1_pos": (c_ - l_.shift(1)) / (h_.shift(1) - l_.shift(1)).replace(0, np.nan) - 0.5}
    for hh in ANCHOR_H:
        anc[f"a_past_ret_{hh}"] = (c_ / c_.shift(hh) - 1.0) / (atr / c_)
    return anc


def build_pair(args: Tuple) -> str:
    pair, heads, *rest = args
    phase = int(rest[0]) if rest else 0
    cache = rest[1] if len(rest) > 1 else f"cache_{TF}"
    from feature_lab.features import grid_geometry
    from target_lab.core.data import load_feather
    t0 = time.time()
    path = os.path.join(OUT, cache, f"{pair}.feather")
    if os.path.exists(path):
        return f"{pair}: есть"
    keep = mr_pool_features()
    if phase:                                            # блок Г: сдвинутые свечи — признаки MR считаются заново на них (кэш MR — фаза 0)
        from feature_lab.core.pipeline import build_all_groups
        from feature_lab.features import regime_ext
        df = phase_candles(pair, phase)
        regime_ext.set_bpd(24 // int(TF[:-1]))
        raw, _ = build_all_groups(df, MR_GROUPS)
        mr = raw.reindex(columns=keep).reset_index(drop=True)
        cd = df.index
    else:
        src = os.path.join(MR_CACHE, f"{pair}.feather")
        if not os.path.exists(src):
            return f"{pair}: нет кэша MR"
        mr = pd.read_feather(src, columns=["date"] + keep)
        cd = pd.DatetimeIndex(pd.to_datetime(mr["date"], utc=True))
        df = load_feather(USERDATA, "binance", f"{pair}/USDT:USDT", TF, "futures")
    n_full = len(df)
    step = pd.Series(df.index[1:] - df.index[:-1])
    gaps = int((step != pd.Timedelta(TF)).sum())
    cols: Dict[str, np.ndarray] = {}
    geo = grid_geometry.build(df).reindex(cd)
    for c in geo.columns:
        cols[GEO + c] = geo[c].to_numpy(dtype=np.float32)
    for h in heads:
        cols[f"y_{h}"] = gl.head_label(df, h, TF).reindex(cd).to_numpy(dtype=np.float32)
    ctx = gl._context(df, TF)
    any_l = np.zeros(len(df), dtype=bool)
    any_s = np.zeros(len(df), dtype=bool)
    for k in gl.CARRIERS_2H:
        sl, ss, _ = gl.setup_signals(df, k, _ctx=ctx)
        any_l |= sl
        any_s |= ss
        for nm, v in ((f"m_{k}", sl | ss), (f"m_{k}_l", sl), (f"m_{k}_s", ss)):
            cols[nm] = pd.Series(v, index=df.index).reindex(cd).fillna(False).to_numpy(dtype=bool)
    for nm, v in (("m_any", any_l | any_s), ("m_any_l", any_l), ("m_any_s", any_s)):
        cols[nm] = pd.Series(v, index=df.index).reindex(cd).fillna(False).to_numpy(dtype=bool)
    ref = gl.ref_columns(df, TF).reindex(cd)
    for c in ref.columns:
        cols[c] = ref[c].to_numpy(dtype=np.float32)
    # якоря тавтологии (`screen_v2._anchors`, как MR) — по свечам пары
    for k, v in anchor_cols(df).items():
        cols[k] = v.reindex(cd).to_numpy(dtype=np.float32)
    X = mr[keep].replace([np.inf, -np.inf], np.nan).astype(np.float32)
    out = pd.concat([X, pd.DataFrame(cols, index=X.index)], axis=1)
    out.insert(0, "date", cd)
    out.to_feather(path)
    return (f"{pair}: кэш MR {len(cd)} баров ({cd[0].date()} → {cd[-1].date()}), свечи {n_full} (разрывов шага {gaps}), "
            f"сетапов g {int(cols['m_g'].sum())} gw {int(cols['m_gw'].sum())}, {time.time() - t0:.0f} с")


def add_cols_pair(args: Tuple) -> str:
    """Дописать в готовый кэш пары метки y_<голова> и правила ref_*, которых в нём нет (итерация 7: ext_3 / ext_9, ref_ext_3 / ref_ext_9).
    Те же формулы и свечи, что у build_pair; сверка: пересчёт y_ext_6 и ref_ext_6 против кэша (max |разница|)."""
    pair, heads, phase, cache = args
    from target_lab.core.data import load_feather
    t0 = time.time()
    path = os.path.join(OUT, cache, f"{pair}.feather")
    if not os.path.exists(path):
        return f"{pair}: нет кэша"
    d = pd.read_feather(path)
    cd = pd.DatetimeIndex(pd.to_datetime(d["date"], utc=True))
    df = phase_candles(pair, phase) if phase else load_feather(USERDATA, "binance", f"{pair}/USDT:USDT", TF, "futures")
    added = []
    for h in heads:
        c = f"y_{h}"
        if c not in d.columns:
            d[c] = gl.head_label(df, h, TF).reindex(cd).to_numpy(dtype=np.float32)
            added.append(c)
    ref = gl.ref_columns(df, TF).reindex(cd)
    for c in ref.columns:
        if c not in d.columns:
            d[c] = ref[c].to_numpy(dtype=np.float32)
            added.append(c)
    anc = anchor_cols(df)
    for c, v in anc.items():
        if c not in d.columns:
            d[c] = v.reindex(cd).to_numpy(dtype=np.float32)
            added.append(c)
    chk = {}
    for c, v in (("y_ext_6", gl.head_label(df, "ext_6", TF).reindex(cd)), ("ref_ext_6", ref["ref_ext_6"])):
        if c in d.columns:
            a_, b_ = d[c].to_numpy(dtype=np.float64), v.to_numpy(dtype=np.float32).astype(np.float64)
            both = np.isfinite(a_) & np.isfinite(b_)
            chk[c] = (float(np.abs(a_[both] - b_[both]).max()) if both.any() else float("nan"), int((np.isfinite(a_) != np.isfinite(b_)).sum()))
    if added:
        d.to_feather(path)
    return f"{pair}: + {added}; сверка (max|Δ|, расхождений NaN) {chk}; {time.time() - t0:.0f} с"


def audit() -> Dict:
    """Аудит масштаба grid_geometry (правило MR: среднее |x| 2022–2024 различается между 6 парами > 20 раз → исключить) + m_dp."""
    geo_cols = None
    med = {}
    for p in AUDIT_PAIRS:
        d = load_cache(p)
        if geo_cols is None:
            geo_cols = [c for c in d.columns if c.startswith(GEO)]
        w = (d["date"] >= pd.Timestamp("2022-01-01", tz="UTC")) & (d["date"] < pd.Timestamp("2025-01-01", tz="UTC"))
        med[p] = d.loc[w, geo_cols].abs().mean()
    m = pd.DataFrame(med)
    ratio = m.max(axis=1) / m.replace(0, np.nan).min(axis=1)
    m["ratio"] = ratio
    m["scale_dep"] = ratio > SCALE_RATIO
    m.to_csv(os.path.join(OUT, "scale_audit_geo.csv"))
    keep_geo = sorted(m.index[~m["scale_dep"]])
    drop_geo = sorted(m.index[m["scale_dep"]])
    keep = mr_pool_features() + keep_geo
    res = {"tf": TF, "scale_ratio": SCALE_RATIO, "pairs": AUDIT_PAIRS, "keep": keep, "drop_geo": drop_geo, "n_mr": len(mr_pool_features()),
           "n_geo": len(keep_geo)}
    json.dump(res, open(os.path.join(OUT, f"pool_features_{TF}.json"), "w"), ensure_ascii=False, indent=1)
    return {"n_keep": len(keep), "n_geo": len(keep_geo), "drop_geo": {f: round(float(ratio[f]), 1) for f in drop_geo}}


def add_dp_pair(args) -> str:
    """Популяция предсказаний m_dp: все признаки пула конечны (одна на все головы — сравнения гейтов на общей популяции)."""
    pair, cache = (args, CACHE) if isinstance(args, str) else args
    path = os.path.join(OUT, cache, f"{pair}.feather")
    d = pd.read_feather(path)
    feats = pool_features()
    d["m_dp"] = np.isfinite(d[feats].to_numpy(dtype=np.float32)).all(axis=1)
    d.to_feather(path)
    dd = pd.to_datetime(d["date"], utc=True)
    w = (dd >= pd.Timestamp("2022-01-01", tz="UTC")) & (dd < pd.Timestamp("2026-01-01", tz="UTC"))
    sh_g = float(d.loc[w & d["m_g"], "m_dp"].mean()) if (w & d["m_g"]).any() else float("nan")
    sh_gw = float(d.loc[w & d["m_gw"], "m_dp"].mean()) if (w & d["m_gw"]).any() else float("nan")
    first = dd[d["m_dp"]].min() if d["m_dp"].any() else None
    return f"{pair}: m_dp на сетапах 2022–2025 g {sh_g:.3f} gw {sh_gw:.3f}; первый бар популяции {first}"


def load_cache(pair: str, cols: Optional[List[str]] = None) -> pd.DataFrame:
    df = pd.read_feather(os.path.join(OUT, CACHE, f"{pair}.feather"), columns=cols)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df


def pairs_present() -> List[str]:
    return [p for p in PAIRS_ALL if os.path.exists(os.path.join(OUT, CACHE, f"{p}.feather"))]


def _mask_values(df: pd.DataFrame, col: str) -> np.ndarray:
    if col == "m_all":
        return np.zeros(len(df), dtype=bool)
    return df[col].to_numpy().astype(bool)


def sample_rows(df: pd.DataFrame, head: str, start: str, end: str, seed: int = SEED_SAMPLE, mask: Optional[str] = None,
                other_frac: float = OTHER_FRAC) -> pd.DataFrame:
    """Строки выборки головы в [start, end): бары маски (+ доля other_frac прочих у рыночных голов; маска all — ALL_FRAC всех баров)."""
    w = ((df["date"] >= pd.Timestamp(start, tz="UTC")) & (df["date"] < pd.Timestamp(end, tz="UTC")) & df[f"y_{head}"].notna()).to_numpy()
    col = head_mask_col(head, mask)
    rng = np.random.default_rng(seed)
    u = rng.random(len(df))
    if col == "m_all":
        take = w & (u < ALL_FRAC)
    else:
        m = _mask_values(df, col)
        take = w & m
        if not is_outcome(head) and other_frac > 0:
            take = take | (w & ~m & (u < other_frac))
    return df.loc[take]


def pooled(head: str, start: str, end: str, pairs: Optional[List[str]] = None, cols: Optional[List[str]] = None,
           mask: Optional[str] = None, other_frac: float = OTHER_FRAC) -> pd.DataFrame:
    parts = []
    for i, p in enumerate(pairs or pairs_present()):
        d = load_cache(p, cols)
        s = sample_rows(d, head, start, end, seed=SEED_SAMPLE + i, mask=mask, other_frac=other_frac)
        parts.append(s.assign(pair=p))
    out = pd.concat(parts, ignore_index=True)
    return out.sort_values(["date", "pair"], kind="stable").reset_index(drop=True)


def _need_cols(head: str, mask: Optional[str], extra: List[str]) -> List[str]:
    col = head_mask_col(head, mask)
    base = ["date", f"y_{head}"] + ([] if col == "m_all" else [col])
    test_col = head_mask_col(head, None)                  # тест IC — бары маски по умолчанию (сетап, где работает гейт)
    return list(dict.fromkeys(base + [test_col] + extra))


# ----------------------------------------------------------------------------------------------
# Скрин меток (логика screen_v2 под маской: P1 2022–23 → 2024, P2 2022–24 → 2025)
# ----------------------------------------------------------------------------------------------
def _fit_ic(Xtr: pd.DataFrame, ytr: np.ndarray, Xte: pd.DataFrame, yte: np.ndarray, shuffle_seed: Optional[int] = None) -> float:
    from scipy.stats import spearmanr
    from xgboost import XGBRegressor
    if len(Xtr) < 300 or len(Xte) < 100:
        return float("nan")
    y = ytr.astype(float).copy()
    if shuffle_seed is not None:
        np.random.default_rng(shuffle_seed).shuffle(y)
    mdl = XGBRegressor(n_estimators=200, max_depth=4, subsample=0.8, colsample_bytree=0.8, learning_rate=0.05, tree_method="hist",
                       random_state=42, n_jobs=int(os.environ.get("FL_N_JOBS", "2")), verbosity=0)
    mdl.fit(Xtr, y)
    ic = spearmanr(mdl.predict(Xte), yte).correlation
    return float(ic) if ic == ic else float("nan")


def _split(df: pd.DataFrame, tr0: str, tr1: str, te0: str, te1: str, gap_bars: int) -> Tuple[pd.DataFrame, pd.DataFrame]:
    gap = pd.Timedelta(hours=gap_bars * int(TF[:-1]))
    tr = df[(df["date"] >= pd.Timestamp(tr0, tz="UTC")) & (df["date"] < pd.Timestamp(tr1, tz="UTC") - gap)]
    te = df[(df["date"] >= pd.Timestamp(te0, tz="UTC")) & (df["date"] < pd.Timestamp(te1, tz="UTC"))]
    return tr, te


def screen(heads: List[str], mask: Optional[str], other_frac: float) -> pd.DataFrame:
    from scipy.stats import spearmanr
    feats = pool_features()
    rows = []
    for h in heads:
        t0 = time.time()
        H = head_horizon(h)
        anchors = [head_ref_col(h), "a_vol_pct_200", "a_c1_pos", "a_atr_pct", f"a_past_ret_{H}"]
        tcol = head_mask_col(h, None)
        df = pooled(h, "2022-01-01", "2026-01-01", cols=_need_cols(h, mask, feats + anchors), mask=mask, other_frac=other_frac)
        y = f"y_{h}"
        res = {"head": h, "mask": who_tag(mask, other_frac), "H": H, "rows": len(df), "rows_test_mask": int(df[tcol].sum())}
        ics, triv = [], []
        for (tr0, tr1, te0, te1) in (("2022-01-01", "2024-01-01", "2024-01-01", "2025-01-01"), ("2022-01-01", "2025-01-01", "2025-01-01", "2026-01-01")):
            tr, te = _split(df, tr0, tr1, te0, te1, H)
            te_m = te[te[tcol].astype(bool)]
            ics.append(_fit_ic(tr[feats], tr[y].values, te_m[feats], te_m[y].values))
            best, name = 0.0, "-"
            for a in anchors:
                ok = te_m[a].notna() & te_m[y].notna()
                if ok.sum() < 100:
                    continue
                ic = spearmanr(te_m.loc[ok, a], te_m.loc[ok, y]).correlation
                if ic == ic and abs(ic) > best:
                    best, name = abs(float(ic)), a
            triv.append((best, name))
        tr, te = _split(df, "2022-01-01", "2025-01-01", "2025-01-01", "2026-01-01", H)
        te_m = te[te[tcol].astype(bool)]
        floor = float(np.percentile([_fit_ic(tr[feats], tr[y].values, te_m[feats], te_m[y].values, shuffle_seed=s) for s in (11, 22, 33)], 95))
        ic1, ic2 = ics
        (t1, a1), (t2, a2) = triv
        s1 = ic1 == ic1 and ic1 > floor + 0.02
        s2 = ic2 == ic2 and ic2 > floor + 0.02
        if not s1 and not s2:
            verd = "NOISE"
        elif s1 and not s2:
            verd = "NO-TRANSFER"
        elif s2 and not s1:
            verd = "UNSTABLE"
        elif ic1 - t1 < 0.05 and ic2 - t2 < 0.05:
            verd = "ANCHOR"
        else:
            verd = "CANDIDATE"
        res.update({"ic_2024": ic1, "ic_2025": ic2, "floor": floor, "triv_2024": t1, "anchor_2024": a1, "triv_2025": t2, "anchor_2025": a2,
                    "verdict": verd, "secs": time.time() - t0})
        print(json.dumps(res, ensure_ascii=False), flush=True)
        rows.append(res)
    out = pd.DataFrame(rows)
    path = os.path.join(OUT, f"screen_{TF}.csv")
    if os.path.exists(path):
        old = pd.read_csv(path)
        old = old[~(old["head"].isin(out["head"]) & (old["mask"] == who_tag(mask, other_frac)))]
        out = pd.concat([old, out], ignore_index=True)
    out.to_csv(path, index=False)
    return out


# ----------------------------------------------------------------------------------------------
# Отбор P и hold-out 2025
# ----------------------------------------------------------------------------------------------
def holdout_ic(df: pd.DataFrame, head: str, feats: List[str]) -> Dict:
    """IC ядра на 2025 (обучение 2022–2024 минус горизонт, тест — бары маски головы по умолчанию 2025) против пола перемешанной метки."""
    H = head_horizon(head)
    y = f"y_{head}"
    tr, te = _split(df, SEL_START, SEL_END, SEL_END, HOLD_END, H)
    te_m = te[te[head_mask_col(head, None)].astype(bool)]
    if not feats:
        return {"ic_2025": float("nan"), "floor": float("nan"), "n_test": len(te_m)}
    ic = _fit_ic(tr[feats], tr[y].values, te_m[feats], te_m[y].values)
    floor = float(np.percentile([_fit_ic(tr[feats], tr[y].values, te_m[feats], te_m[y].values, shuffle_seed=s) for s in (11, 22, 33)], 95))
    return {"ic_2025": ic, "floor": floor, "n_test": int(len(te_m)), "confirmed": bool(ic == ic and ic > floor)}


def select_one(head: str, mask: Optional[str], other_frac: float) -> Dict:
    from feature_lab.core.pipeline import run_selection
    t0 = time.time()
    tag = who_tag(mask, other_frac)
    path = os.path.join(OUT, f"sel_{TF}", f"{head}__{tag}.json")
    if os.path.exists(path):
        return json.load(open(path))
    feats = pool_features()
    df = pooled(head, SEL_START, HOLD_END, cols=_need_cols(head, mask, feats), mask=mask, other_frac=other_frac)
    sel = df[df["date"] < pd.Timestamp(SEL_END, tz="UTC")]
    st = run_selection(sel[feats].reset_index(drop=True), sel[f"y_{head}"].reset_index(drop=True), dict(SEL_CFG))
    final = list(st.get("final_features", []))
    tcol = head_mask_col(head, None)
    res = {"head": head, "who": tag, "tf": TF, "mask_col": head_mask_col(head, mask), "rows_sel": int(len(sel)),
           "rows_mask_sel": int(sel[tcol].sum()), "final": final, "perm": {f: float(st["perm_scores"].get(f, np.nan)) for f in final},
           "perm_rank": {f: i + 1 for i, f in enumerate([f for f, v in sorted(st.get("perm_scores", {}).items(), key=lambda kv: -kv[1])])},
           "vif": {k: float(v) for k, v in st.get("vif", {}).items()}, "after_corr": len(st.get("after_corr", [])),
           "after_mi": len(st.get("after_mi", []))}
    res["holdout"] = holdout_ic(df, head, final)
    res["secs"] = time.time() - t0
    os.makedirs(os.path.dirname(path), exist_ok=True)
    json.dump(res, open(path, "w"), ensure_ascii=False, indent=1)
    return res


def union_add(heads: List[str], tag: str) -> Dict:
    """Дописать в sets_2h.json наборы голов из sel_2h/<голова>__<тег>.json в набор с именем тега (прочие наборы не трогаются)."""
    path = os.path.join(OUT, f"sets_{TF}.json")
    sets = json.load(open(path)) if os.path.exists(path) else {}
    added = {}
    for h in heads:
        pth = os.path.join(OUT, f"sel_{TF}", f"{h}__{tag}.json")
        if not os.path.exists(pth):
            continue
        sets.setdefault(tag, {})[h] = json.load(open(pth))["final"]
        added[h] = len(sets[tag][h])
    json.dump(sets, open(path, "w"), ensure_ascii=False, indent=1)
    return {"set": tag, "added": added}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["cache", "addcols", "audit", "dp", "screen", "select", "unionm"])
    ap.add_argument("--heads", nargs="*", default=None)
    ap.add_argument("--workers", type=int, default=2)
    ap.add_argument("--pairs", nargs="*", default=None)
    ap.add_argument("--mask", default=None, help="база маски выборки рыночных голов: any (по умолчанию) | g | k1 | ... | gw | all")
    ap.add_argument("--other-frac", type=float, default=OTHER_FRAC, help="доля прочих баров в выборке рыночной головы")
    ap.add_argument("--phase", type=int, default=0, help="блок Г: 1 — кэш на свечах 2h из 1h со сдвигом 1 ч (каталог cache_2h_p1, признаки MR пересчитаны)")
    a = ap.parse_args()
    global CACHE
    if a.phase:
        CACHE = f"cache_{TF}_p{a.phase}"
    os.makedirs(os.path.join(OUT, CACHE), exist_ok=True)
    heads = a.heads or HEADS_ALL
    if a.cmd == "cache":
        jobs = [(p, heads, a.phase, CACHE) for p in (a.pairs or PAIRS_ALL)]
        with Pool(a.workers) as pool:
            for msg in pool.imap_unordered(build_pair, jobs):
                print(msg, flush=True)
    elif a.cmd == "addcols":
        jobs = [(p, heads, a.phase, CACHE) for p in (a.pairs or pairs_present())]
        with Pool(a.workers) as pool:
            for msg in pool.imap_unordered(add_cols_pair, jobs):
                print(msg, flush=True)
    elif a.cmd == "audit":
        print(json.dumps(audit(), ensure_ascii=False, indent=1))
    elif a.cmd == "dp":
        with Pool(a.workers) as pool:
            for msg in pool.imap_unordered(add_dp_pair, [(p, CACHE) for p in (a.pairs or pairs_present())]):
                print(msg, flush=True)
    elif a.cmd == "screen":
        screen(heads, a.mask, a.other_frac)
    elif a.cmd == "select":
        for h in heads:
            r = select_one(h, a.mask, a.other_frac)
            print(json.dumps({k: r[k] for k in ("head", "who", "rows_sel", "rows_mask_sel", "final", "holdout", "secs") if k in r},
                             ensure_ascii=False), flush=True)
    elif a.cmd == "unionm":
        print(json.dumps(union_add(heads, who_tag(a.mask, a.other_frac)), ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
