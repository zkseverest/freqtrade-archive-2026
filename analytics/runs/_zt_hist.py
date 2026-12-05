#!/usr/bin/env python3
"""Анализ истории сделок ZEC 2h (22.10.2026, перед свипом супертренда). docker VPS-2 (pandas). Только цены: без дней/времени, фандинга, ордерфлоу.
По сделке: ATR14 (Wilder) сигнального бара 2h, цена первого входа p0, MFE / MAE в ATR по 1h high/low внутри сделки, итог в ATR по цене выхода,
отдано от пика (MFE − итог), ход в нашу сторону после выхода за 12 / 24 / 36 баров 2h (в ATR от цены выхода), бар достижения MFE.
Выход: analytics/runs/m2h/zl/hist_trades.csv + сводки в stdout."""
import json, zipfile
from pathlib import Path
import numpy as np, pandas as pd
ZD = Path("/freqtrade/backtest_results/m2h/m2h"); DD = Path("/freqtrade/zldata/binance/futures"); OUT = Path("/freqtrade/analytics/runs/m2h/zl")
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
rows = []
for car, v in CAR.items():
    for y in (2022, 2023, 2024, 2025, 2026):
        for t in load(ZD / f"zl_{v}_L3_{y}.zip"):
            o = pd.Timestamp(t["open_date"]); c = pd.Timestamp(t["close_date"]); s = -1.0 if t["is_short"] else 1.0
            ent = [x for x in t["orders"] if x.get("ft_is_entry")]
            p0 = float(ent[0]["safe_price"]) if ent else float(t["open_rate"])
            sig = h2.index[h2.index < o.floor("2h")]
            if not len(sig): continue
            a = float(atr.loc[sig[-1]])
            path = h1.loc[(h1.index >= o.floor("1h")) & (h1.index < c.ceil("1h"))]
            if path.empty or a <= 0: continue
            fav = (path.high - p0) * s if s > 0 else (p0 - path.low)
            adv = (p0 - path.low) if s > 0 else (path.high - p0)
            mfe, mae = float(fav.max()) / a, float(adv.max()) / a
            k_mfe = int(np.argmax(fav.to_numpy())) // 2
            res = (float(t["close_rate"]) - p0) * s / a
            post = {}
            for nb in (12, 24, 36):
                pp = h1.loc[(h1.index >= c.ceil("1h")) & (h1.index < c.ceil("1h") + pd.Timedelta(hours=2 * nb))]
                post[nb] = (float(((pp.high - float(t["close_rate"])) if s > 0 else (float(t["close_rate"]) - pp.low)).max()) / a) if len(pp) else np.nan
            rows.append(dict(carrier=car, year=y, side="S" if s < 0 else "L", exit=t["exit_reason"], pnl=float(t["profit_abs"]), stake=float(t["stake_amount"]),
                             bars=int((c - o).total_seconds() // 7200), atr_pct=100 * a / p0, mfe=mfe, mae=mae, res=res, giveback=mfe - res, bar_mfe=k_mfe,
                             post12=post[12], post24=post[24], post36=post[36]))
df = pd.DataFrame(rows); OUT.mkdir(parents=True, exist_ok=True); df.to_csv(OUT / "hist_trades.csv", index=False)
pd.set_option("display.width", 250); pd.set_option("display.max_columns", 30)
def q(s, p): return s.quantile(p)
for car, g in df.groupby("carrier", sort=False):
    w, l = g[g.pnl > 0], g[g.pnl <= 0]
    print(f"\n===== {car}: сделок {len(g)}, прибыльных {len(w)} ({100*len(w)/len(g):.0f} %), Σ {g.pnl.sum():+.0f}, ATR % медиана {g.atr_pct.median():.2f}")
    print("по причине выхода: N / доля / Σ USDT / ср. итог ATR / медиана MFE ATR / медиана отдано ATR / медиана баров / ход после выхода 24 бара медиана ATR")
    for ex, e in g.groupby("exit"):
        print(f"  {ex:22} {len(e):4} {100*len(e)/len(g):5.1f}% {e.pnl.sum():+8.0f} {e.res.mean():+6.2f} {e.mfe.median():6.2f} {e.giveback.median():6.2f} {e.bars.median():5.0f} {e.post24.median():6.2f}")
    print(f"  прибыльные: MFE медиана {w.mfe.median():.2f} ATR (p75 {q(w.mfe,.75):.2f}), итог медиана {w.res.median():.2f}, отдано медиана {w.giveback.median():.2f} ATR; "
          f"после выхода за 24 бара ещё ≥ 2 ATR в нашу сторону: {100*(w.post24 >= 2).mean():.0f} %, ≥ 4 ATR: {100*(w.post24 >= 4).mean():.0f} %")
    print(f"  убыточные: MFE до убытка медиана {l.mfe.median():.2f} ATR; были в плюсе ≥ 1 ATR: {100*(l.mfe >= 1).mean():.0f} %, ≥ 2 ATR: {100*(l.mfe >= 2).mean():.0f} %, ≥ 3 ATR: {100*(l.mfe >= 3).mean():.0f} %; "
          f"MAE медиана {l.mae.median():.2f}; бар MFE медиана {l.bar_mfe.median():.0f}")
    print(f"  все: MFE ≥ 6 ATR (тейк) {100*(g.mfe >= 6).mean():.0f} %, MFE ≥ 9 ATR {100*(g.mfe >= 9).mean():.0f} %, MFE ≥ 12 ATR {100*(g.mfe >= 12).mean():.0f} %; "
          f"бар MFE у прибыльных медиана {w.bar_mfe.median():.0f}, p75 {q(w.bar_mfe,.75):.0f}")
    by = g.groupby("year").agg(N=("pnl", "size"), S=("pnl", "sum"), mfe=("mfe", "median"), give_w=("giveback", lambda x: x[g.loc[x.index, "pnl"] > 0].median()),
                               mfe_l=("mfe", lambda x: x[g.loc[x.index, "pnl"] <= 0].median()), atrp=("atr_pct", "median"))
    print("  по годам (N, Σ, медиана MFE, отдано у прибыльных, MFE убыточных, ATR %):"); print(by.round(2).to_string())
