"""Аудит меток трека ZEC: базовые частоты исходов tp / sl / timeout по годам для креста ema5/20,
стоп 3 / тейк 6 ATR14 при горизонтах метки 12 / 24 / 36 свечей. Логика 1:1 с `_build_heads`
движка (вход open[t+1], барьеры от ATR бара сигнала, одновременное касание → sl)."""
import sys
import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.signals._ma_cross_core import atr as ma_atr, cross_dir  # noqa: E402

df = pd.read_feather("/home/dev/trade/user-data-ai/data/binance/futures/ZEC_USDT_USDT-2h-futures.feather")
df["date"] = pd.to_datetime(df["date"], utc=True)
df = df[(df["date"] >= "2021-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
op, hi, lo = df["open"].to_numpy(float), df["high"].to_numpy(float), df["low"].to_numpy(float)
a = ma_atr(df).to_numpy(float)
cd = cross_dir(df, 5, 20, "ema").to_numpy(float)
years = df["date"].dt.year.to_numpy()
sl_m, tp_m = 3.0, 6.0

rows = []
for H in (12, 24, 36):
    for t in range(len(df) - H - 1):
        d = cd[t]
        if d == 0.0 or not np.isfinite(a[t]) or a[t] <= 0:
            continue
        entry, atr_t = op[t + 1], a[t]
        hh, ll = hi[t + 1:t + 1 + H], lo[t + 1:t + 1 + H]
        if d > 0:
            tp_h, sl_h = hh >= entry + tp_m * atr_t, ll <= entry - sl_m * atr_t
        else:
            tp_h, sl_h = ll <= entry - tp_m * atr_t, hh >= entry + sl_m * atr_t
        tp_i = int(np.argmax(tp_h)) if tp_h.any() else H + 1
        sl_i = int(np.argmax(sl_h)) if sl_h.any() else H + 1
        out = "tp" if tp_i < sl_i else ("sl" if sl_i <= H else "to")
        rows.append((H, int(years[t]), out))
r = pd.DataFrame(rows, columns=["H", "год", "исход"])
for H in (12, 24, 36):
    sub = r[r.H == H]
    tab = pd.crosstab(sub["год"], sub["исход"], normalize="index").round(3)
    tab["крестов"] = sub.groupby("год").size()
    print(f"\n=== горизонт метки {H} свечей = {H * 2} ч ===")
    print(tab.to_string())
    tot = sub["исход"].value_counts(normalize=True).round(3).to_dict()
    print("всего:", tot, "| отношение sl/tp:", round(tot.get("sl", 0) / max(tot.get("tp", 1e-9), 1e-9), 2))
