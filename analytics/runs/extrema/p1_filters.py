#!/usr/bin/env python3
"""
Extrema_Swing — анализ фильтров на ногах P1 (журнал Extrema_Swing_Research.md §1b, гипотезы H1–H14).

Вопрос: какие условия на баре подтверждения экстремума A отделяют прибыльные ноги (ход к следующему экстремуму B) от убыточных.
Объект: ноги `runs/extrema/p1/legs.parquet` (2h, детекторы zz20hl и ext6, обе стороны), признаки — только по барам ≤ бара подтверждения c.
Исходы на ногу (в ATR14 бара подтверждения, нетто издержек 0.12 %):
  net — «от подтверждения до подтверждения» (P1);
  r21 — стоп 1 ATR / тейк 2 ATR от цены входа, первое касание по high / low баров удержания (оба в одном баре → стоп), иначе выход по open бара x;
  r32 — стоп 2 ATR / тейк 3 ATR, то же.
Проверка фильтра: по годам 2022–2025 (+ 2026 информация) средний исход отобранных ног против всех и против p95 случайных подвыборок
того же размера (200 розыгрышей); фильтр «держит», если отобранные > всех и > p95 в ≥ 3 годах из 4 по net или r21.
Дерево: DecisionTreeRegressor (глубина ≤ 3, лист ≥ 2 % выборки) на 2022–2023 → листья проверяются на 2024–2025 и 2026.
"""
from __future__ import annotations

import argparse
import sys
import time
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.signals import mr_core as mc                       # noqa: E402
from analytics.signals import ici_core as ic                      # noqa: E402
from analytics.signals import extrema_core as xc                  # noqa: E402
from analytics.signals import outside_bar_long, outside_bar_short, pinbar_long, pinbar_short, ppr_long, ppr_short  # noqa: E402

DETS = ("zz20hl", "ext6")
IS_YEARS = (2022, 2023, 2024, 2025)
FB_BODY = 0.6            # «полнотелый» бар: тело ≥ 60 % диапазона
BPD = 12                 # баров 2h в сутках


def load_pair(data_dir: Path, pair: str, tf: str) -> pd.DataFrame:
    df = pd.read_feather(data_dir / f"{pair}_USDT_USDT-{tf}-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.drop_duplicates("date").sort_values("date").set_index("date")
    return df[["open", "high", "low", "close", "volume"]].astype(float)


def _run_len(m: np.ndarray) -> np.ndarray:
    idx = np.arange(len(m))
    last_false = np.maximum.accumulate(np.where(~m, idx, -1))
    return np.where(m, idx - last_false, 0)


def _daily_pattern(df: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray]:
    """Разворотный паттерн (PPR / пин / outside) на ПОСЛЕДНЕМ ЗАКРЫТОМ дне, спроецированный на бары 2h (shift 1 день)."""
    d = df[["open", "high", "low", "close", "volume"]].resample("1D").agg(
        {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}).dropna()
    up = (ppr_long.compute(d) | pinbar_long.compute(d) | outside_bar_long.compute(d)).fillna(False).astype(float)
    dn = (ppr_short.compute(d) | pinbar_short.compute(d) | outside_bar_short.compute(d)).fillna(False).astype(float)
    up = up.shift(1).reindex(df.index, method="ffill").fillna(0).to_numpy()
    dn = dn.shift(1).reindex(df.index, method="ffill").fillna(0).to_numpy()
    return up, dn


def pair_features(df: pd.DataFrame) -> Dict[str, np.ndarray]:
    """Ряды признаков по барам (все причинные: только бар t и прошлое)."""
    o, h, l, c, v = (df[k].to_numpy(float) for k in ("open", "high", "low", "close", "volume"))
    n = len(df)
    atr = mc.atr(df, 14).to_numpy(float)
    atr3 = mc.atr(df, 3).to_numpy(float)
    rng = np.maximum(h - l, 1e-12)
    body = c - o
    fb_up = (body > 0) & (body / rng >= FB_BODY)
    fb_dn = (body < 0) & (-body / rng >= FB_BODY)
    vol_ma = pd.Series(v).rolling(20, min_periods=20).mean().to_numpy()
    ema20 = mc.ema(df["close"], 20).to_numpy(float)
    ema50 = mc.ema(df["close"], 50).to_numpy(float)
    rsi = mc.rsi(df["close"], 14).to_numpy(float)
    low240 = pd.Series(l).rolling(20 * BPD, min_periods=20 * BPD).min().to_numpy()
    high240 = pd.Series(h).rolling(20 * BPD, min_periods=20 * BPD).max().to_numpy()
    low720 = pd.Series(l).rolling(60 * BPD, min_periods=60 * BPD).min().to_numpy()
    high720 = pd.Series(h).rolling(60 * BPD, min_periods=60 * BPD).max().to_numpy()
    base_rng = (pd.Series(h).rolling(24, min_periods=24).max() - pd.Series(l).rolling(24, min_periods=24).min()).to_numpy() / atr
    dpat_up, dpat_dn = _daily_pattern(df)
    return dict(n=n, o=o, h=h, l=l, c=c, v=v, atr=atr, atr3=atr3, fb_up=fb_up, fb_dn=fb_dn,
                run_up=_run_len(fb_up), run_dn=_run_len(fb_dn), cum_up=np.cumsum(fb_up), cum_dn=np.cumsum(fb_dn),
                vol_rel=v / vol_ma, cum_v=np.cumsum(v / vol_ma), rng_atr=rng / atr, ema20=ema20, ema50=ema50, rsi=rsi,
                low240=low240, high240=high240, low720=low720, high720=high720, base_rng=base_rng,
                dpat_up=dpat_up, dpat_dn=dpat_dn, dow=df.index.dayofweek.to_numpy())


def leg_features(lg: pd.DataFrame, F: Dict[str, np.ndarray], det: str) -> pd.DataFrame:
    """Признаки ноги на баре подтверждения c и на баре экстремума A. Для ext-детекторов A = c − O — ПЕРВЫЙ подтверждённый
    экстремум серии (idx0 в legs.parquet может быть сдвинут правилом чередования на более поздний, глубокий экстремум —
    это будущее относительно входа; замечание директора 21.10). Для ZigZag idx0 ≤ c всегда."""
    c, s = lg["c"].to_numpy(int), lg["s"].to_numpy(int)
    a = (c - int(det[3:])) if det.startswith("ext") else lg["idx0"].to_numpy(int)
    a = np.maximum(a, 0)
    long = s > 0
    out = pd.DataFrame(index=lg.index)
    # H1 импульс полнотелых баров: серия полнотелых баров в сторону ноги, заканчивающаяся на c; доля полнотелых на отрезке A→c
    out["fb_run"] = np.where(long, F["run_up"][c], F["run_dn"][c])
    span = np.maximum(c - a, 1)
    out["fb_share"] = np.where(long, F["cum_up"][c] - F["cum_up"][a], F["cum_dn"][c] - F["cum_dn"][a]) / span
    # H2 объём: на баре подтверждения и средний на отрезке A→c (к MA20)
    out["vol_c"] = F["vol_rel"][c]
    out["vol_lag"] = (F["cum_v"][c] - F["cum_v"][a]) / span
    # H3 кульминация на баре A: объём и диапазон бара экстремума
    out["vol_A"] = F["vol_rel"][a]
    out["rng_A"] = F["rng_atr"][a]
    # H4 старший экстремум: A — минимум (максимум) 20 / 60 дней
    out["hi20"] = np.where(long, F["l"][a] <= F["low240"][a] * (1 + 1e-9), F["h"][a] >= F["high240"][a] * (1 - 1e-9)).astype(float)
    out["hi60"] = np.where(long, F["l"][a] <= F["low720"][a] * (1 + 1e-9), F["h"][a] >= F["high720"][a] * (1 - 1e-9)).astype(float)
    # H4b дневной разворотный паттерн (последний закрытый день) в сторону ноги
    out["dpat"] = np.where(long, F["dpat_up"][c], F["dpat_dn"][c])
    # H7 волатильность: расширение на подтверждении
    out["atr_exp"] = F["atr3"][c] / F["atr"][c]
    # H8 скорость подтверждения
    out["speed"] = c - a
    # H9 RSI на A в шкале «перепроданность для стороны» (0 — экстремальная перепроданность)
    out["rsi_A"] = np.where(long, F["rsi"][a], 100.0 - F["rsi"][a])
    # H13 растянутость на входе: расстояние close[c] от EMA20 / EMA50 в сторону ноги (ATR)
    out["d_ema20"] = s * (F["c"][c] - F["ema20"][c]) / F["atr"][c]
    out["d_ema50"] = s * (F["c"][c] - F["ema50"][c]) / F["atr"][c]
    # H14 база перед A: размах 24 баров до A в ATR
    out["base_rng"] = F["base_rng"][np.maximum(a - 1, 0)]
    out["dow"] = F["dow"][c]
    return out


def money_outcomes(lg: pd.DataFrame, F: Dict[str, np.ndarray], stop: float, take: float) -> np.ndarray:
    """Исход со стопом / тейком от цены входа по барам удержания e … x−1 (первое касание; оба в баре → стоп), ATR нетто."""
    e, x, s, cost = lg["e"].to_numpy(int), lg["x"].to_numpy(int), lg["s"].to_numpy(int), lg["cost"].to_numpy(float)
    c = lg["c"].to_numpy(int)
    o, h, l, atr = F["o"], F["h"], F["l"], F["atr"]
    out = np.empty(len(lg))
    for i in range(len(lg)):
        en, a = o[e[i]], atr[c[i]]
        res = None
        if s[i] > 0:
            tp, sl = en + take * a, en - stop * a
            for b in range(e[i], x[i]):
                if l[b] <= sl:
                    res = -stop; break
                if h[b] >= tp:
                    res = take; break
        else:
            tp, sl = en - take * a, en + stop * a
            for b in range(e[i], x[i]):
                if h[b] >= sl:
                    res = -stop; break
                if l[b] <= tp:
                    res = take; break
        if res is None:
            res = s[i] * (o[x[i]] - en) / a
        out[i] = res - cost[i]
    return out


# --------------------------------------------------------------------------------------------------------------------
# Фильтры (пре-регистрация — журнал §1b); каждый — булево условие на признаках ноги
# --------------------------------------------------------------------------------------------------------------------
def filters(d: pd.DataFrame) -> Dict[str, np.ndarray]:
    long = d["s"].to_numpy() > 0
    fund_with = np.where(long, d["fund"].to_numpy() < 0, d["fund"].to_numpy() > 0)     # лонг при f < 0, шорт при f > 0
    return {
        "H1 fb_run≥2": (d["fb_run"] >= 2).to_numpy(),
        "H1 fb_run≥3": (d["fb_run"] >= 3).to_numpy(),
        "H1 fb_share≥0.5": (d["fb_share"] >= 0.5).to_numpy(),
        "H2 vol_c≥1.5": (d["vol_c"] >= 1.5).to_numpy(),
        "H2 vol_lag≥1.3": (d["vol_lag"] >= 1.3).to_numpy(),
        "H3 climax A (vol≥2 ∧ rng≥2)": ((d["vol_A"] >= 2.0) & (d["rng_A"] >= 2.0)).to_numpy(),
        "H3 vol_A≥2": (d["vol_A"] >= 2.0).to_numpy(),
        "H4 A = экстремум 20 дн": (d["hi20"] > 0).to_numpy(),
        "H4 A = экстремум 60 дн": (d["hi60"] > 0).to_numpy(),
        "H4b дневной паттерн": (d["dpat"] > 0).to_numpy(),
        "H5 нога по дневному режиму": (d["reg_with"] > 0).to_numpy(),
        "H5 нога против режима": (d["reg_with"] < 0).to_numpy(),
        "H6 коррекция 0.3–0.8 пред. импульса": ((d["depth_prev"] >= 0.3) & (d["depth_prev"] <= 0.8)).to_numpy(),
        "H6 пред. импульс ≥ 4 ATR": (d["L_prev2"] >= 4.0).to_numpy(),
        "H7 vrank терциль 3": (d["vrank"] >= 0.67).to_numpy(),
        "H7 vrank терциль 1": (d["vrank"] < 0.33).to_numpy(),
        "H7 atr_exp≥1.2": (d["atr_exp"] >= 1.2).to_numpy(),
        "H7 atr_exp≤0.8": (d["atr_exp"] <= 0.8).to_numpy(),
        "H8 speed≤2": (d["speed"] <= 2).to_numpy(),
        "H8 speed≥6": (d["speed"] >= 6).to_numpy(),
        "H9 rsi_A<30": (d["rsi_A"] < 30).to_numpy(),
        "H10 фандинг в сторону (f<0 лонг / f>0 шорт)": fund_with,
        "H11 час 3–11 UTC": ((d["hour"] >= 3) & (d["hour"] < 11)).to_numpy(),
        "H11 будни": (d["dow"] < 5).to_numpy(),
        "H12 HL/LH структура (A выше пред. мин.)": (d["hl"] > 0).to_numpy(),
        "H12 LL/HH (A ниже пред. мин.)": (d["hl"] < 0).to_numpy(),
        "H13 не растянут: d_ema20≤1": (d["d_ema20"] <= 1.0).to_numpy(),
        "H13 растянут: d_ema20≥2": (d["d_ema20"] >= 2.0).to_numpy(),
        "H14 база 24 б ≤ 6 ATR": (d["base_rng"] <= 6.0).to_numpy(),
        "H1∧H2 fb_run≥2 ∧ vol_c≥1.5": ((d["fb_run"] >= 2) & (d["vol_c"] >= 1.5)).to_numpy(),
        "H3∧H4 climax ∧ экстремум 20 дн": ((d["vol_A"] >= 2.0) & (d["rng_A"] >= 2.0) & (d["hi20"] > 0)).to_numpy(),
        "H6∧H1 коррекция 0.3–0.8 ∧ fb_run≥2": ((d["depth_prev"] >= 0.3) & (d["depth_prev"] <= 0.8) & (d["fb_run"] >= 2)).to_numpy(),
        "H5∧H7 по режиму ∧ vrank т3": ((d["reg_with"] > 0) & (d["vrank"] >= 0.67)).to_numpy(),
    }


def build(a: argparse.Namespace) -> None:
    data, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    legs = pd.read_parquet(Path(a.legs))
    legs = legs[(legs["tf"] == "2h") & (legs["det"].isin(DETS))].copy()
    parts: List[pd.DataFrame] = []
    t0 = time.time()
    for pi, pair in enumerate(sorted(legs["pair"].unique())):
        df = load_pair(data, pair, "2h")
        F = pair_features(df)
        for det in DETS:
            lg = legs[(legs["pair"] == pair) & (legs["det"] == det)].sort_values("leg").copy()
            if lg.empty:
                continue
            lg["L_prev2"] = lg["L"].shift(2)
            lg["depth_prev"] = lg["L_prev"] / lg["L_prev2"]
            lg["hl"] = lg["s"] * (lg["p0"] - lg["p0"].shift(2))                 # A против предыдущего пивота того же вида
            lg["deepened"] = (lg["idx0"] > lg["c"]).astype(int)      # факт: после входа экстремум углубился (не фильтр)
            feats = leg_features(lg, F, det)
            lg = pd.concat([lg, feats], axis=1)
            lg["r21"] = money_outcomes(lg, F, 1.0, 2.0)
            lg["r32"] = money_outcomes(lg, F, 2.0, 3.0)
            parts.append(lg)
        print(f"[{pi + 1}] {pair}: {time.time() - t0:.0f} с", flush=True)
    d = pd.concat(parts, ignore_index=True)
    d.to_parquet(out / "legs_feat.parquet", index=False)
    print("готово:", d.shape, flush=True)


def _pf(x: np.ndarray) -> float:
    pos, neg = x[x > 0].sum(), -x[x < 0].sum()
    return float(pos / neg) if neg > 0 else float("inf")


def _clean(d: pd.DataFrame) -> pd.DataFrame:
    """Ноги с idx0 > c (после входа случился более глубокий экстремум того же вида) — честные сделки, их НЕ исключать:
    исключение отбирало бы ноги по будущему (разбор директора 21.10). Функция только печатает их долю."""
    bad = (d["c"] < d["idx0"]).to_numpy()
    print(f"ног, у которых экстремум углубился после входа (idx0 > c): {int(bad.sum())} из {len(d)} — НЕ исключаются (исключение = отбор по будущему)", flush=True)
    return d.reset_index(drop=True)


def evaluate(a: argparse.Namespace) -> None:
    out = Path(a.out)
    d = _clean(pd.read_parquet(out / "legs_feat.parquet"))
    rng = np.random.default_rng(a.seed)
    fl = filters(d)
    years = sorted(d["year"].unique())
    md: List[str] = [f"# Extrema_Swing — фильтры на ногах P1 (2h; {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime())})\n",
                     "Исходы в ATR нетто: net — до следующего подтверждения; r21 — стоп 1 / тейк 2 ATR; r32 — стоп 2 / тейк 3. "
                     "Ячейка года: N отобранных · средний исход отобранных · средний исход всех · p95 случайных подвыборок того же размера (200). "
                     "**Жирным** — отобранные > всех и > p95. «Лет» — число лет IS 2022–2025 с таким превышением; фильтр держит при ≥ 3.\n"]
    rows_all = []
    for det in DETS:
        for side in ("long", "short", "both"):
            sub = d[d["det"] == det] if side == "both" else d[(d["det"] == det) & (d["s"] == (1 if side == "long" else -1))]
            if sub.empty:
                continue
            for oc in ("net", "r21", "r32"):
                md.append(f"## {det} · {side} · исход {oc}\n")
                md.append("| фильтр | доля | " + " | ".join(str(y) for y in years) + " | лет | PF отобр. IS | PF всех IS |")
                md.append("|---|---|" + "---|" * (len(years) + 3))
                base_is = sub[sub["year"].isin(IS_YEARS)][oc].to_numpy()
                for name, mask_all in fl.items():
                    mask = mask_all[sub.index.to_numpy()] if False else mask_all[d.index.get_indexer(sub.index)]
                    cells, nyears = [], 0
                    for y in years:
                        gy = sub["year"].to_numpy() == y
                        x_all = sub[oc].to_numpy()[gy]
                        x_sel = sub[oc].to_numpy()[gy & mask]
                        if len(x_sel) < 30 or len(x_all) == 0:
                            cells.append("—"); continue
                        smp = rng.choice(x_all, size=(a.draws, len(x_sel)), replace=True).mean(axis=1)
                        p95 = float(np.quantile(smp, 0.95))
                        m_sel, m_all = float(x_sel.mean()), float(x_all.mean())
                        ok = (m_sel > m_all) and (m_sel > p95)
                        if ok and y in IS_YEARS:
                            nyears += 1
                        b = "**" if ok else ""
                        cells.append(f"{len(x_sel)} · {b}{m_sel:+.2f}{b} · {m_all:+.2f} · {p95:+.2f}")
                    share = float(mask.mean())
                    sel_is = sub[sub["year"].isin(IS_YEARS)][oc].to_numpy()[mask[sub["year"].isin(IS_YEARS).to_numpy()]]
                    md.append(f"| {name} | {share:.2f} | " + " | ".join(cells) + f" | {nyears} | {_pf(sel_is):.2f} | {_pf(base_is):.2f} |")
                    rows_all.append({"det": det, "side": side, "outcome": oc, "filter": name, "share": share, "years_pass": nyears,
                                     "mean_sel_is": float(sel_is.mean()) if len(sel_is) else np.nan, "mean_all_is": float(base_is.mean()),
                                     "pf_sel_is": _pf(sel_is) if len(sel_is) else np.nan, "pf_all_is": _pf(base_is), "n_sel_is": int(len(sel_is))})
                md.append("")
    pd.DataFrame(rows_all).to_csv(out / "filters_table.csv", index=False)
    # Сводка: фильтры с ≥ 3 годами
    md.append("## Сводка: фильтры, державшие ≥ 3 лет из 4 (любой исход)\n")
    md.append("| det | side | исход | фильтр | доля | лет | ср. отобр. IS | ср. всех IS | PF отобр. | PF всех | N отобр. IS |\n|---|---|---|---|---|---|---|---|---|---|---|")
    hits = [r for r in rows_all if r["years_pass"] >= 3]
    for r in sorted(hits, key=lambda r: (-r["years_pass"], -r["mean_sel_is"])):
        md.append(f"| {r['det']} | {r['side']} | {r['outcome']} | {r['filter']} | {r['share']:.2f} | {r['years_pass']} | {r['mean_sel_is']:+.3f} | {r['mean_all_is']:+.3f} | {r['pf_sel_is']:.2f} | {r['pf_all_is']:.2f} | {r['n_sel_is']} |")
    if not hits:
        md.append("| — | — | — | нет ни одного | | | | | | | |")
    md.append("")
    (out / "filters.md").write_text("\n".join(md), encoding="utf-8")
    print("фильтров с ≥ 3 годами:", len(hits), flush=True)


FEATS = ["fb_run", "fb_share", "vol_c", "vol_lag", "vol_A", "rng_A", "hi20", "hi60", "dpat", "atr_exp", "speed", "rsi_A", "d_ema20",
         "d_ema50", "base_rng", "dow", "L_prev", "L_prev2", "depth_prev", "hl", "reg_with", "vrank", "fund_with", "hour", "lag"]


def tree(a: argparse.Namespace) -> None:
    """Дерево решений: обучение 2022–2023, проверка листьев на 2024–2025 и 2026 (по детектору и стороне)."""
    from sklearn.tree import DecisionTreeRegressor, export_text
    out = Path(a.out)
    d = _clean(pd.read_parquet(out / "legs_feat.parquet"))
    d["fund_with"] = np.where(d["s"] > 0, -d["fund"], d["fund"])
    md: List[str] = [f"# Extrema_Swing — дерево решений на ногах P1 (2h; обучение 2022–2023, проверка 2024–2025 / 2026)\n",
                     "Глубина ≤ 3, лист ≥ 2 % обучающей выборки. Для каждого листа: N и средний исход на обучении, на проверке 2024–2025 и в 2026; "
                     "p95 — случайные подвыборки того же размера на проверочных годах (200). Лист «переносится», если на проверке средний > среднего всех и > p95.\n"]
    rng = np.random.default_rng(a.seed)
    for det in DETS:
        for side in ("long", "short"):
            for oc in ("net", "r21"):
                sub = d[(d["det"] == det) & (d["s"] == (1 if side == "long" else -1))].copy()
                X = sub[FEATS].replace([np.inf, -np.inf], np.nan).fillna(-999.0)
                tr = sub["year"].isin((2022, 2023)).to_numpy()
                te = sub["year"].isin((2024, 2025)).to_numpy()
                t26 = (sub["year"] == 2026).to_numpy()
                if tr.sum() < 500 or te.sum() < 500:
                    continue
                m = DecisionTreeRegressor(max_depth=a.depth, min_samples_leaf=max(50, int(0.02 * tr.sum())), random_state=a.seed)
                m.fit(X[tr], sub[oc][tr])
                leaf = m.apply(X)
                md.append(f"## {det} · {side} · исход {oc}\n")
                md.append("```\n" + export_text(m, feature_names=FEATS, max_depth=a.depth, decimals=2) + "```")
                md.append("| лист | N обуч | ср. обуч | N 2024–25 | ср. 2024–25 | ср. всех 2024–25 | p95 | N 2026 | ср. 2026 | перенос |\n|---|---|---|---|---|---|---|---|---|---|")
                y_te = sub[oc].to_numpy()[te]
                for lf in np.unique(leaf):
                    sel_tr = (leaf == lf) & tr
                    sel_te = (leaf == lf) & te
                    sel_26 = (leaf == lf) & t26
                    if sel_tr.sum() == 0:
                        continue
                    m_tr = sub[oc].to_numpy()[sel_tr].mean()
                    n_te = int(sel_te.sum())
                    if n_te >= 30:
                        m_te = sub[oc].to_numpy()[sel_te].mean()
                        p95 = float(np.quantile(rng.choice(y_te, size=(a.draws, n_te), replace=True).mean(axis=1), 0.95))
                    else:
                        m_te, p95 = np.nan, np.nan
                    m_26 = sub[oc].to_numpy()[sel_26].mean() if sel_26.sum() >= 10 else np.nan
                    ok = (n_te >= 30) and (m_te > y_te.mean()) and (m_te > p95)
                    md.append(f"| {lf} | {int(sel_tr.sum())} | {m_tr:+.2f} | {n_te} | {m_te:+.2f} | {y_te.mean():+.2f} | {p95:+.2f} | {int(sel_26.sum())} | {m_26:+.2f} | {'✅' if ok else '✗'} |")
                md.append("")
    (out / "tree.md").write_text("\n".join(md), encoding="utf-8")
    print("дерево готово", flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    b = sp.add_parser("build"); b.add_argument("--data", required=True); b.add_argument("--legs", required=True); b.add_argument("--out", required=True)
    e = sp.add_parser("evaluate"); e.add_argument("--out", required=True); e.add_argument("--draws", type=int, default=200); e.add_argument("--seed", type=int, default=42)
    t = sp.add_parser("tree"); t.add_argument("--out", required=True); t.add_argument("--depth", type=int, default=3); t.add_argument("--draws", type=int, default=200); t.add_argument("--seed", type=int, default=42)
    a = ap.parse_args()
    {"build": build, "evaluate": evaluate, "tree": tree}[a.cmd](a)


if __name__ == "__main__":
    main()
