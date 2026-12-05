"""
Grid 1h, часть 7, цикл 3 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.7 п. 1, §2.4): модель XGBoost В БОТЕ — признаки, метки, walk-forward и гейт по портфелю
по свечам бота (образец — `GridRangePooled` bot51). Одна точка истины для движка `strategies_gs/GridRangeP5ML.py` и офлайн-сверки `ge_botml_check.py` (#43).

Те же функции, что строили данные исследования:
  * признаки кэша части 1 (`gh_fl_select.build_pair`): группы feature_lab MR (`<GROUP>__<признак>`, regime_ext.set_bpd(24 / ТФ ч)), grid_geometry, htf__ (`grid_ctx_h.htf_features`),
    fund__ (`grid_ctx_h.funding_features` по файлу фандинга 1h), календарь mk__hour_* / mk__dow_* (`gh_market`: час / день недели МОМЕНТА РЕШЕНИЯ date + ТФ);
  * новые признаки части 7 (`ge_feat.py`): ix_<признак> «пара против MAJ» — колонка пары таблицы индексов `idx_pairs_1h.feather` → `grid_ix.tf_align` (как исследование;
    запасной путь — `grid_ix.pair_vs_index(close пары, ix_lvl_maj)`); ga_<пресет>_<метрика> —
    `grid_area.area_metrics`; gk_8 — `grid_gk.gk_vol(·, 8)`; общерыночные ряды (mk__ рынка, ix_ индексов, xr_) — вне пула цикла 3 и здесь не строятся;
  * метка extw12 (`ge_labels.py`): лонг — min low[t−2..t] ≤ min low[t−12..t−3] и ≤ min low[t+1..t+12]; шорт — зеркально по high; без 12 баров с любой стороны — NaN;
  * обучение — `ge_pool.walk_forward` (окна `mr_pool`: каждые C дней с start, строки сетапов ВСЕХ пар с T ∈ [s − train_days, s − purge 98 ч), `fit_window` + TRAIN_PARAMS, сид);
  * гейт атомов сторон (`ge_stand.ml_gate_sides`): порог — квантиль q баллов последних pf событий портфеля этой стороны строго раньше момента (`mr_gate.portfolio_threshold`,
    мин. событий min_events); вход стороны, если балл СТРОГО выше порога, либо балла / порога нет; события — сигналы узла без ML по всей истории с do_predict
    (дата ≥ start: популяция m_dp кэша на сетапах 2021-07 … 2025 — 100 %, ge_c3_dp.py).
"""
from __future__ import annotations

import importlib
import importlib.util
import os
import sys
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

for _p in ("/home/dev/trade", "/home/dev/trade/analytics"):
    if _p not in sys.path:
        sys.path.append(_p)

MR_GROUPS: List[str] = ["regime_ext", "volatility", "momentum", "trend", "changepoint", "time_features", "microstructure", "mr_geometry"]
GROUP_OF: Dict[str, str] = {"time_features": "time"}                  # модуль → префикс GROUP (прочие совпадают); импорт — только нужных групп
# копия feature_lab на ВПС2 (общая, не правится) — без grid_ctx_h / mr_geometry / volatility и с regime_ext от 14.09 (без set_bpd): модули той версии, что строила кэш
# части 1 (локальная feature_lab, regime_ext от 01.10), — частные копии в ge_fl/ (грузятся по пути; при отсутствии копии — feature_lab.features)
FL_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "ge_fl")
_FL: Dict[str, object] = {}


def fl(name: str):
    """Модуль группы признаков: частная копия ge_fl/<name>.py, иначе feature_lab.features.<name>."""
    if name not in _FL:
        p = os.path.join(FL_DIR, f"{name}.py")
        if os.path.exists(p):
            spec = importlib.util.spec_from_file_location(f"ge_fl_{name}", p)
            mod = importlib.util.module_from_spec(spec)
            spec.loader.exec_module(mod)
            _FL[name] = mod
        else:
            _FL[name] = importlib.import_module(f"feature_lab.features.{name}")
    return _FL[name]
NEW_PREFIX = ("ix_", "ga_", "gk_8")
SIDE_KINDS: Dict[str, int] = {"vetoL": 1, "vetoS": -1, "vetoB": 0}
EXT_O = 12


def _tfh(idx: pd.DatetimeIndex) -> int:
    """ТФ в часах по шагу индекса."""
    st = pd.Series(idx[1:] - idx[:-1]).mode()
    return max(1, int(st.iloc[0] / pd.Timedelta(hours=1))) if len(st) else 1


def read_ix_pairs(indices_dir: str, pair: str, feats: List[str]) -> Optional[pd.DataFrame]:
    """Колонки «пара против индекса» пары из таблицы `idx_pairs_1h.feather` (`ix_<признак>__<SYM>USDT`, часовая сетка) — источник out/e_feat исследования
    (`ge_feat.mix_pair_indices`). Пересчёт по свечам бота от уровня MAJ из idx_1h (там float32) даёт |Δ| до 7e-5 — у XGBoost другие ветвления в 13 % прогнозов (e·32, сверка)."""
    ixf = [f for f in feats if f.startswith("ix_")]
    if not ixf:
        return None
    cols = [f"{f}__{pair}USDT" for f in ixf]
    d = pd.read_feather(os.path.join(indices_dir, "idx_pairs_1h.feather"), columns=["date"] + cols)
    d = d.set_index(pd.DatetimeIndex(pd.to_datetime(d["date"], utc=True))).drop(columns=["date"]).sort_index()
    d.columns = ixf
    return d


def build_features(ohlcv: pd.DataFrame, feats: List[str], maj: Optional[pd.Series] = None, fund: Optional[pd.DataFrame] = None,
                   ix_table: Optional[pd.DataFrame] = None) -> pd.DataFrame:
    """Признаки feats (без side) на барах ohlcv (индекс — начало бара UTC, колонки open / high / low / close / volume); float32, неконечные — NaN.
    ix_* — из ix_table (часовая таблица пары, `read_ix_pairs`; как исследование), иначе — пересчёт `grid_ix.pair_vs_index` от уровня MAJ (maj)."""
    idx = pd.DatetimeIndex(ohlcv.index)
    tfh = _tfh(idx)
    tf = f"{tfh}h"
    want = [f for f in feats if f != "side"]
    groups = {f.split("__", 1)[0] for f in want if "__" in f}
    cols: Dict[str, pd.Series] = {}
    for name in MR_GROUPS:
        if GROUP_OF.get(name, name) not in groups:
            continue
        mod = fl(name)
        if name == "regime_ext":                                       # окна в днях (как кэш: set_bpd(24 / ТФ))
            mod._BPD = int(24 // tfh)
        raw = mod.build(ohlcv)
        for c in raw.columns:
            k = f"{mod.GROUP}__{c}"
            if k in want:
                cols[k] = raw[c]
    if "grid_geometry" in groups:
        geo = fl("grid_geometry").build(ohlcv).reindex(idx)
        for c in geo.columns:
            k = f"grid_geometry__{c}"
            if k in want:
                cols[k] = geo[c]
    if "htf" in groups:
        hf = fl("grid_ctx_h").htf_features(ohlcv, tf)
        for c in hf.columns:
            if c in want:
                cols[c] = hf[c].reindex(idx)
    if "fund" in groups:
        if fund is not None and not fund.empty:
            ff = fl("grid_ctx_h").funding_features(ohlcv, fund, tf)
            for c in ff.columns:
                if c in want:
                    cols[c] = ff[c].reindex(idx)
    if any(f.startswith(("mk__hour_", "mk__dow_")) for f in want):
        d = idx + pd.Timedelta(hours=tfh)                             # момент решения (как gh_market)
        cal = {"mk__hour_sin": np.sin(2 * np.pi * d.hour / 24.0), "mk__hour_cos": np.cos(2 * np.pi * d.hour / 24.0),
               "mk__dow_sin": np.sin(2 * np.pi * d.dayofweek / 7.0), "mk__dow_cos": np.cos(2 * np.pi * d.dayofweek / 7.0)}
        for k, v in cal.items():
            if k in want:
                cols[k] = pd.Series(np.asarray(v, dtype=float), index=idx)
    ixf = [f for f in want if f.startswith("ix_")]
    if ixf and ix_table is not None:
        from analytics.signals import grid_ix
        al = grid_ix.tf_align(ix_table[ixf], idx, tfh)
        for f in ixf:
            cols[f] = al[f]
    elif ixf:
        from analytics.signals import grid_ix
        if maj is None:
            raise ValueError("ge_botml: признаки ix_* без уровня MAJ (ix_lvl_maj)")
        hours = pd.date_range(idx.min(), idx.max() + pd.Timedelta(hours=tfh - 1), freq="1h", tz="UTC")
        close_h = ohlcv["close"].astype(float).reindex(hours) if tfh == 1 else ohlcv["close"].astype(float).reindex(hours).ffill()
        pv = grid_ix.pair_vs_index(pd.DataFrame({"p": close_h}), maj.astype(float).reindex(hours))
        for f in ixf:
            k = f[3:]
            if k not in pv:
                raise ValueError(f"ge_botml: {f} — не признак «пара против индекса» (цикл 3: общерыночные ix_* вне пула)")
            cols[f] = grid_ix.tf_align(pv[k][["p"]], idx, tfh)["p"]
    gaf = [f for f in want if f.startswith("ga_")]
    if gaf:
        from analytics.signals import grid_area as ga
        for pr in sorted({f.split("_")[1] for f in gaf}):
            m = ga.area_metrics(ohlcv, tf, pr)
            for c in m.columns:
                k = f"ga_{pr}_{c}"
                if k in gaf:
                    cols[k] = m[c].reindex(idx)
    if "gk_8" in want:
        from analytics.signals import grid_gk
        cols["gk_8"] = grid_gk.gk_vol(ohlcv, 8)
    miss = [f for f in want if f not in cols]
    if miss:
        raise ValueError(f"ge_botml: не построены признаки {miss}")
    X = pd.DataFrame({f: pd.Series(cols[f]).to_numpy(dtype=np.float32) for f in want}, index=idx)
    return X.replace([np.inf, -np.inf], np.nan)


def label_extw12(high: np.ndarray, low: np.ndarray, rows: np.ndarray, side: np.ndarray) -> np.ndarray:
    """Метка extw12 на строках rows (side ±1) — формула `ge_labels.py`."""
    n = len(high)
    y = np.full(len(rows), np.nan, dtype=np.float32)
    O = EXT_O
    with np.errstate(invalid="ignore"):
        for k, (i, s) in enumerate(zip(rows, side)):
            i = int(i)
            if i + O >= n or i - O < 0:
                continue
            if s == 1:
                pl = np.nanmin(low[i - 2:i + 1])
                y[k] = float(pl <= np.nanmin(low[i - O:i - 2]) and pl <= np.nanmin(low[i + 1:i + 1 + O]))
            else:
                ph = np.nanmax(high[i - 2:i + 1])
                y[k] = float(ph >= np.nanmax(high[i - O:i - 2]) and ph >= np.nanmax(high[i + 1:i + 1 + O]))
    return y


LABELS = {"extw12": label_extw12}


def parse_atoms(spec: str) -> Tuple[List[Tuple[str, str, float]], Dict[str, int]]:
    """'vetoL:extw12:0.4+vetoS:extw12:0.4@pf100,m10' → атомы сторон и опции (pf, min_events); иные атомы — ошибка (движок цикла 3 знает только vetoL / vetoS / vetoB)."""
    body, _, opt = spec.partition("@")
    o = {"pf": 100, "min_events": 10}
    for tok in (opt.split(",") if opt else []):
        if tok.startswith("pf"):
            o["pf"] = int(tok[2:])
        elif tok.startswith("m"):
            o["min_events"] = int(tok[1:])
        else:
            raise ValueError(f"ge_botml: опция порога {tok} не поддержана")
    atoms = []
    for a in body.split("+"):
        p = a.split(":")
        if len(p) != 3 or p[0] not in SIDE_KINDS:
            raise ValueError(f"ge_botml: атом {a} — нужен vetoL / vetoS / vetoB:<голова>:<q>")
        atoms.append((p[0], p[1], float(p[2])))
    return atoms, o


def side_gate(t: np.ndarray, side: np.ndarray, scores: Dict[str, np.ndarray], atoms: List[Tuple[str, str, float]], pf: int, min_events: int) -> np.ndarray:
    """Допуск событий портфеля (t нс, side ±1, баллы голов) — как `ge_stand.ml_gate_sides` на сигнальных барах (do_predict уже учтён отбором событий)."""
    from analytics.signals import mr_gate
    ok = np.ones(len(t), dtype=bool)
    for kind, h, q in atoms:
        sv = SIDE_KINDS[kind]
        sc = np.asarray(scores[h], dtype=float)
        sel = (side == sv) if sv != 0 else np.ones(len(t), dtype=bool)
        ut, thr = mr_gate.portfolio_threshold(t[sel], sc[sel], q, pf, min_events)
        pos = np.clip(np.searchsorted(ut, t), 0, max(len(ut) - 1, 0))
        th = np.full(len(t), np.nan)
        if len(ut):
            hit = ut[pos] == t
            th[hit] = thr[pos[hit]]
        apply = (side == sv) if sv != 0 else np.ones(len(t), dtype=bool)
        with np.errstate(invalid="ignore"):
            good = (sc > th) | ~np.isfinite(sc) | ~np.isfinite(th)
        ok &= ~apply | good
    return ok


def read_maj(indices_dir: str) -> pd.Series:
    """Уровень индекса MAJ_cap (ix_lvl_maj) на часовой сетке — тот же ряд, из которого `build_indices.py` строил таблицу «пара против индекса»."""
    d = pd.read_feather(os.path.join(indices_dir, "idx_1h.feather"), columns=["date", "ix_lvl_maj"])
    return pd.Series(d["ix_lvl_maj"].to_numpy(dtype=float), index=pd.DatetimeIndex(pd.to_datetime(d["date"], utc=True))).sort_index()
