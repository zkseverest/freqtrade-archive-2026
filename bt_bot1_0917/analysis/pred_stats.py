"""Качество живых предсказаний bot1 (historic_predictions.pkl) по неделям + пропускная
способность гейтов + доказательство «замороженных» кросс-рыночных признаков в обучении."""
from __future__ import annotations

import numpy as np
import pandas as pd
import talib
from scipy.stats import spearmanr

A = "/w/analysis"
D = "/w/data_live/binance/futures"
LIVE_START = pd.Timestamp("2026-06-23 17:00", tz="UTC")
TRAJ = [12, 24, 36, 48]

pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 300)


def realized(d: pd.DataFrame) -> pd.DataFrame:
    """Реализованные таргеты по формулам стратегии (traj_slope, regime_persistence N=24)."""
    c, h, l = d["close"], d["high"], d["low"]
    atr = pd.Series(talib.ATR(h.values, l.values, c.values, timeperiod=14), index=d.index)
    atr_pct = (atr / c).clip(lower=1e-9)
    rets = {p: ((c.shift(-p) / c - 1.0) / atr_pct).clip(-20, 20) for p in TRAJ}
    hh = np.array(TRAJ, float)
    hc = hh - hh.mean()
    ts = sum(hc[i] * rets[TRAJ[i]] for i in range(4)) / float((hc ** 2).sum())
    ef = c.ewm(span=50, adjust=False).mean()
    es = c.ewm(span=200, adjust=False).mean()
    reg = np.sign(ef - es)
    rp = sum((reg.shift(-k) == reg).astype(float) for k in range(1, 25)) / 24
    o = d["open"]
    ph, pl, pc, po = h.shift(1), l.shift(1), c.shift(1), o.shift(1)
    ppr_l = (pc < po) & (pl < l.shift(2)) & (c > o) & (c > ph) & (l >= pl)
    ppr_s = (pc > po) & (ph > h.shift(2)) & (c < o) & (c < pl) & (h <= ph)
    return pd.DataFrame({"ts_real": ts, "rp_real": rp, "atr_pct": atr_pct,
                         "ppr_l": ppr_l, "ppr_s": ppr_s})


hp = pd.read_pickle(f"{A}/historic_predictions.pkl")
rows = []
allp = []
for pair, df in hp.items():
    sym = pair.replace("/", "_").replace(":", "_")
    d = pd.read_feather(f"{D}/{sym}-1h-futures.feather")
    d["date"] = pd.to_datetime(d["date"], utc=True)
    d = d.set_index("date")
    r = realized(d)
    x = df.copy()
    x["date"] = pd.to_datetime(x["date_pred"], utc=True)
    x = x.set_index("date").join(r, how="left")
    x["pair"] = pair
    allp.append(x)
P = pd.concat(allp)
P = P[P.index >= LIVE_START]
P["week"] = P.index.tz_localize(None).to_period("W-SUN").start_time
P["t1"] = P["&-fwd_sharpe"]
P["t2"] = P["&-dt_regime_persistence"]
P["g_l"] = P.t1 > 0.05
P["g_s"] = P.t1 < -0.05
P["g2"] = (P.t2 > 0.0) & (P.t2 < 0.9)
P["dp"] = P.do_predict == 1


def wstats(g: pd.DataFrame) -> pd.Series:
    """Недельные метрики модели и гейтов."""
    v = g.dropna(subset=["ts_real"])
    ic1 = spearmanr(v.t1, v.ts_real)[0] if len(v) > 30 else np.nan
    v2 = g.dropna(subset=["rp_real"])
    ic2 = spearmanr(v2.t2, v2.rp_real)[0] if len(v2) > 30 else np.nan
    hit = (np.sign(v.t1) == np.sign(v.ts_real)).mean() if len(v) else np.nan
    ppr = g.ppr_l | g.ppr_s
    ent = (g.ppr_l & g.g_l | g.ppr_s & g.g_s) & g.g2 & g.dp
    return pd.Series({
        "IC_T1": round(ic1, 3), "hit_T1%": round(100 * hit, 1),
        "IC_T2": round(ic2, 3),
        "med_T1": round(g.t1.median(), 3), "med_T1_real": round(v.ts_real.median(), 3),
        "std_T1": round(g.t1.std(), 3),
        "med_T2": round(g.t2.median(), 3), "med_T2_real": round(v2.rp_real.median(), 3),
        "pass_T1%": round(100 * (g.g_l | g.g_s).mean(), 1),
        "pass_T2%": round(100 * g.g2.mean(), 1),
        "do_pred%": round(100 * g.dp.mean(), 1),
        "PPR_bars": int(ppr.sum()), "entries_sig": int(ent.sum()),
        "ATR%": round(100 * g.atr_pct.median(), 2),
    })


print("=== НЕДЕЛИ (все 15 пар) ===")
W = P.groupby("week").apply(wstats)
print(W.to_string())
print("\ncorr(ATR% недели, med_T2) =", round(W["ATR%"].corr(W["med_T2"]), 2),
      "| corr(ATR%, pass_T2%) =", round(W["ATR%"].corr(W["pass_T2%"]), 2),
      "| corr(med_T2, entries) =", round(W["med_T2"].corr(W["entries_sig"]), 2))

print("\n=== ПО ПАРАМ (весь live) ===")
print(P.groupby("pair").apply(wstats).drop(columns=["ATR%"]).to_string())

print("\n=== В целом по live ===")
print(wstats(P).to_string())
# IC по всем парам в пуле и доля правильного знака на PPR-входах
ent = P[((P.ppr_l & P.g_l) | (P.ppr_s & P.g_s)) & P.g2 & P.dp].dropna(subset=["ts_real"])
ent_dir = np.where(ent.ppr_l & ent.g_l, 1, -1)
print(f"сигналов входа: {len(ent)}, знак реализованного traj_slope совпал с направлением: "
      f"{100 * (np.sign(ent.ts_real) == ent_dir).mean():.1f}%")
# DI: сколько PPR-баров отсёк do_predict
ppr = P[P.ppr_l | P.ppr_s]
print(f"PPR-баров: {len(ppr)}, do_predict=1: {100 * ppr.dp.mean():.1f}%, "
      f"DI_values медиана {P.DI_values.median():.3f}, p95 {P.DI_values.quantile(.95):.3f}")

print("\n=== ЗАМОРОЖЕННЫЕ ПРИЗНАКИ: обучающая выборка XRP (модель 13.09) ===")
tr = pd.read_pickle(f"{A}/xrp_trained_df_0913.pkl")
print("shape", tr.shape)
cols = [c for c in tr.columns if "cm_" in c or "funding" in c]
dates = None
try:
    dates = pd.read_pickle(f"{A}/xrp_trained_dates_0913.pkl")
except Exception:
    pass
for c in cols:
    s = tr[c].reset_index(drop=True)
    # длина хвоста с одним и тем же значением
    last = s.iloc[-1]
    same = (s == last)[::-1]
    tail = int(same.cumprod().sum())
    print(f"{c[:40]:40s} nunique={s.nunique():5d}  хвост-константа {tail:5d} строк из {len(s)} ({100 * tail / len(s):.0f}%)  last={last:.6f}")
