#!/usr/bin/env python3
"""Потенциал удержания сделок ZEC 2h (22.10.2026): от цены первого входа держим только со стопом 3 ATR (без тейка и тайм-барьера),
горизонт 216 баров 2h; MFE до стопа (или до конца горизонта) в ATR и бар его достижения. Входы — из hist_trades.csv (_zt_hist.py). docker VPS-2."""
import json, zipfile
from pathlib import Path
import numpy as np, pandas as pd
ZD = Path("/freqtrade/backtest_results/m2h/m2h"); DD = Path("/freqtrade/zldata/binance/futures")
def rd(tf):
    d = pd.read_feather(DD / f"ZEC_USDT_USDT-{tf}-futures.feather"); d["date"] = pd.to_datetime(d["date"], utc=True)
    return d.drop_duplicates("date").set_index("date").sort_index()
h2, h1 = rd("2h"), rd("1h")
tr = pd.concat([h2.high - h2.low, (h2.high - h2.close.shift()).abs(), (h2.low - h2.close.shift()).abs()], axis=1).max(axis=1)
atr = tr.ewm(alpha=1 / 14, adjust=False).mean()
def load(z):
    f = zipfile.ZipFile(z); n = [x for x in f.namelist() if x.endswith(".json") and "_config" not in x and "meta" not in x][0]
    d = json.loads(f.read(n)); return [t for s in d["strategy"].values() for t in s["trades"]]
CAR = {"B_k1 (ML, bot36)": "m_B_k1_c7", "A_k4 (ML, bot37)": "m_A_k4_c7", "база голая": "n0_base", "база + слои (zbl_k4)": "n5_zbl_k4"}
H = 216
for car, v in CAR.items():
    R = []
    for y in (2022, 2023, 2024, 2025, 2026):
        for t in load(ZD / f"zl_{v}_L3_{y}.zip"):
            o = pd.Timestamp(t["open_date"]); s = -1.0 if t["is_short"] else 1.0
            ent = [x for x in t["orders"] if x.get("ft_is_entry")]; p0 = float(ent[0]["safe_price"]) if ent else float(t["open_rate"])
            sig = h2.index[h2.index < o.floor("2h")]
            if not len(sig): continue
            a = float(atr.loc[sig[-1]]); stop = p0 - s * 3 * a
            p = h1.loc[(h1.index >= o.floor("1h")) & (h1.index < o.floor("1h") + pd.Timedelta(hours=2 * H))]
            if p.empty: continue
            adv_hit = (p.low <= stop) if s > 0 else (p.high >= stop)
            k = int(np.argmax(adv_hit.to_numpy())) if adv_hit.any() else len(p)
            q = p.iloc[:max(k, 1)]
            fav = ((q.high - p0) if s > 0 else (p0 - q.low)) / a
            R.append(dict(pnl=float(t["profit_abs"]), mfe=float(fav.max()), bar=int(np.argmax(fav.to_numpy())) // 2, stopped=bool(adv_hit.any()),
                          real=(float(t["close_rate"]) - p0) * s / a))
    d = pd.DataFrame(R); w = d[d.pnl > 0]; l = d[d.pnl <= 0]
    print(f"\n== {car}: {len(d)} входов; держим только со стопом 3 ATR, горизонт {H} баров")
    print(f"  потенциал MFE до стопа: медиана {d.mfe.median():.2f} ATR, p75 {d.mfe.quantile(.75):.2f}, p90 {d.mfe.quantile(.9):.2f}; доля ≥ 6 ATR {100*(d.mfe>=6).mean():.0f} %, ≥ 9 {100*(d.mfe>=9).mean():.0f} %, ≥ 12 {100*(d.mfe>=12).mean():.0f} %, ≥ 18 {100*(d.mfe>=18).mean():.0f} %")
    print(f"  прибыльные в бэктесте: итог медиана {w.real.median():.2f} ATR, потенциал медиана {w.mfe.median():.2f} (p75 {w.mfe.quantile(.75):.2f}), бар пика медиана {w.bar.median():.0f} (p75 {w.bar.quantile(.75):.0f})")
    print(f"  убыточные в бэктесте: потенциал медиана {l.mfe.median():.2f} ATR; ≥ 3 ATR {100*(l.mfe>=3).mean():.0f} %, ≥ 6 ATR {100*(l.mfe>=6).mean():.0f} %")
