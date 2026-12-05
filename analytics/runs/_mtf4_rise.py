#!/usr/bin/env python3
"""Дополнение к карте §14.1: «по тренду ТФ И вола ТФ РАСТЁТ» (динамика, не уровень).
Растёт: день — ATR14% сегодня > ATR14% 5 дней назад; неделя — ATR8% > 4 недели назад.
Также «сильный тренд (|ход| верхний терциль) И вола растёт». Сделки 4 конструкций, IS 2022–25 + 2026."""
import sys
sys.path.insert(0, "/root/freqtrade-ai/analytics/runs")
import numpy as np, pandas as pd
from _mtf4_state_map import NODES, DATA, load_trades, atr_pct, YEARS_IS, wr, cell

def tf_state(df, rule, atr_n, k):
    o = df.set_index("date").resample(rule, label="left", closed="left").agg(
        {"open": "first", "high": "max", "low": "min", "close": "last"}).dropna().reset_index()
    o["avail"] = o["date"] + pd.tseries.frequencies.to_offset(rule)
    e5 = o["close"].ewm(span=5, adjust=False).mean(); e20 = o["close"].ewm(span=20, adjust=False).mean()
    o["atr"] = atr_pct(o, atr_n); o["trend"] = (e5 - e20) / o["close"] * 100
    o["rise"] = (o["atr"] > o["atr"].shift(k)).astype(float)
    o.loc[o["atr"].shift(k).isna(), "rise"] = np.nan
    return o[["avail", "atr", "trend", "rise"]]

allt = []
for name, (key, stems) in NODES.items():
    d4 = pd.read_feather(DATA / f"{key}_USDT_USDT-4h-futures.feather"); d4["date"] = pd.to_datetime(d4["date"], utc=True)
    tr = load_trades(stems).sort_values("open"); tr["open"] = tr["open"].astype("datetime64[us, UTC]")
    dirn = np.where(tr["short"], -1.0, 1.0)
    for pref, (rule, n, k) in {"d": ("1D", 14, 5), "w": ("W-MON", 8, 4)}.items():
        st = tf_state(d4, rule, n, k).sort_values("avail"); st["avail"] = st["avail"].astype("datetime64[us, UTC]")
        m = pd.merge_asof(tr, st, left_on="open", right_on="avail", direction="backward")
        tr[f"{pref}_aligned"] = np.sign(m["trend"].values) == dirn
        tr[f"{pref}_rise"] = m["rise"].values == 1.0
        tr[f"{pref}_tabs"] = m["trend"].abs().values
    tr["node"] = name; allt.append(tr)
full = pd.concat(allt, ignore_index=True)
df = full[full.year.isin(YEARS_IS)].copy()
for pref in ("d", "w"):
    df[f"{pref}_strong"] = df.groupby("node")[f"{pref}_tabs"].rank(pct=True) > 2/3

def block(d, title):
    print("─" * 100); print(title)
    for pref, lab in (("d", "ДЕНЬ"), ("w", "НЕДЕЛЯ")):
        a, r = d[f"{pref}_aligned"], d[f"{pref}_rise"]
        print(f"  {lab}: вола растёт {cell(d[r]['pnl'])} · не растёт {cell(d[~r]['pnl'])}")
        print(f"    по тренду И растёт   {cell(d[a & r]['pnl'])} | по тренду И не растёт {cell(d[a & ~r]['pnl'])}")
        print(f"    против  И растёт     {cell(d[~a & r]['pnl'])} | против  И не растёт   {cell(d[~a & ~r]['pnl'])}")
        if f"{pref}_strong" in d:
            s = d[f"{pref}_strong"]
            print(f"    сильный тренд И растёт {cell(d[s & r]['pnl'])} | сильный И не растёт {cell(d[s & ~r]['pnl'])} | слабый И растёт {cell(d[~s & r]['pnl'])}")

block(df, "IS 2022–25, pooled 4 пары (mean/WR/N (Σ))")
for y in YEARS_IS:
    g = df[df.year == y]
    da, dr = g["d_aligned"], g["d_rise"]
    print(f"  {y}: день по∧растёт {g[da & dr]['pnl'].mean():+5.2f}/{len(g[da & dr])} · по∧не {g[da & ~dr]['pnl'].mean():+5.2f}/{len(g[da & ~dr])} · "
          f"неделя по∧растёт {g[g.w_aligned & g.w_rise]['pnl'].mean():+5.2f}/{len(g[g.w_aligned & g.w_rise])} · по∧не {g[g.w_aligned & ~g.w_rise]['pnl'].mean():+5.2f}/{len(g[g.w_aligned & ~g.w_rise])}")
print("─" * 100); print("ПО ПАРАМ (день: по∧растёт | по∧не | против∧растёт | против∧не):")
for n in NODES:
    s = df[df.node == n]; a, r = s["d_aligned"], s["d_rise"]
    print(f"  {n:11s} {cell(s[a & r]['pnl'])} | {cell(s[a & ~r]['pnl'])} | {cell(s[~a & r]['pnl'])} | {cell(s[~a & ~r]['pnl'])}")
print("ПО ПАРАМ (неделя: по∧растёт | по∧не | против∧растёт | против∧не):")
for n in NODES:
    s = df[df.node == n]; a, r = s["w_aligned"], s["w_rise"]
    print(f"  {n:11s} {cell(s[a & r]['pnl'])} | {cell(s[a & ~r]['pnl'])} | {cell(s[~a & r]['pnl'])} | {cell(s[~a & ~r]['pnl'])}")
f26 = full[full.year == 2026].copy()
for pref in ("d", "w"):
    f26[f"{pref}_strong"] = False
block(f26.drop(columns=["d_strong", "w_strong"]), "2026 (инфо)")
