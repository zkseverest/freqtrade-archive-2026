"""Сид-реплики сверки bot1: вариант данных (full / live-like) × период × сид 42/44/46.
Итоги по прогонам, коридор #33 к live, таблица пара × вариант × сид × период."""
from __future__ import annotations

import glob
import json
import zipfile

import numpy as np
import pandas as pd

W = "/w"
PER = {"p1": ("2026-06-23", "2026-08-24"), "p2": ("2026-08-24", "2026-09-14")}
pd.set_option("display.width", 300)
pd.set_option("display.max_rows", 400)
pd.set_option("display.max_columns", 40)


def load(tag: str) -> pd.DataFrame:
    z = sorted(glob.glob(f"{W}/results/{tag}/backtest-result-*.zip"))[-1]
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        js = json.loads(zf.read(name))
    t = pd.DataFrame(js["strategy"]["PPRFreqAI_TC_F0nf"]["trades"])
    t["open_date"] = pd.to_datetime(t["open_date"], utc=True)
    return t.rename(columns={"profit_abs": "pnl"})


def agg(p: pd.Series) -> dict:
    gl = -p[p < 0].sum()
    return {"N": len(p), "PnL": round(p.sum(), 2), "WR%": round(100 * (p > 0).mean(), 1),
            "PF": round(p[p > 0].sum() / gl, 2) if gl > 0 else np.nan}


live = pd.read_csv(f"{W}/analysis/bot1_trades.csv")
live["open_date"] = pd.to_datetime(live["open_date"], utc=True, format="mixed")
live = live[live.is_open == 0].rename(columns={"close_profit_abs": "pnl"})

rows, pair_cols = [], {}
for per, (a, b) in PER.items():
    a, b = pd.Timestamp(a, tz="UTC"), pd.Timestamp(b, tz="UTC")
    L = live[(live.open_date >= a) & (live.open_date < b)]
    lr = agg(L.pnl)
    rows.append({"период": per, "вариант": "LIVE", "сид": "-", **lr})
    pair_cols[(per, "LIVE", "-")] = L.groupby("pair").pnl.sum()
    for var in ("full", "live"):
        for sd in (42, 44, 46):
            tag = f"{var}_{per}" if sd == 42 else f"{var}_{per}_s{sd}"
            B = load(tag)
            B = B[(B.open_date >= a) & (B.open_date < b)]
            r = agg(B.pnl)
            dN = 100 * (lr["N"] / r["N"] - 1)
            inside = abs(dN) <= 25 and abs(lr["WR%"] - r["WR%"]) <= 7 and abs(lr["PF"] - r["PF"]) <= 0.25
            rows.append({"период": per, "вариант": "полные данные" if var == "full" else "BTC/SOL заморожены",
                         "сид": sd, **r, "ΔN%": round(dN, 1), "ΔWR": round(lr["WR%"] - r["WR%"], 1),
                         "ΔPF": round(lr["PF"] - r["PF"], 2), "коридор": "внутри" if inside else "ВНЕ"})
            pair_cols[(per, var, sd)] = B.groupby("pair").pnl.sum()

R = pd.DataFrame(rows)
print("=== ПРОГОНЫ ===")
print(R.to_string(index=False))

print("\n=== СВОДКА ПО СИДАМ (медиана / мин / макс PnL; медиана PF) ===")
g = R[R.вариант != "LIVE"].groupby(["период", "вариант"])
print(pd.DataFrame({"PnL_med": g.PnL.median(), "PnL_min": g.PnL.min(), "PnL_max": g.PnL.max(),
                    "PF_med": g.PF.median(), "N_med": g.N.median(),
                    "в коридоре": g.коридор.apply(lambda s: f"{(s == 'внутри').sum()}/3")}).to_string())

print("\n=== ПАРА × ВАРИАНТ × СИД × ПЕРИОД (PnL USDT) ===")
T = pd.DataFrame(pair_cols).fillna(0.0).round(1)
for per in PER:
    X = T[[c for c in T.columns if c[0] == per]].copy()
    X.columns = [f"{c[1]}{'' if c[2] == '-' else '_s' + str(c[2])}" for c in X.columns]
    X["full_med"] = X[[c for c in X.columns if c.startswith("full_")]].median(axis=1)
    X["frozen_med"] = X[[c for c in X.columns if c.startswith("live_")]].median(axis=1)
    X["full>0 из 3"] = (X[[c for c in X.columns if c.startswith("full_s")]] > 0).sum(axis=1)
    X["frozen>0 из 3"] = (X[[c for c in X.columns if c.startswith("live_s")]] > 0).sum(axis=1)
    X = X.sort_values("LIVE")
    print(f"\n--- {per} ---  (live_sXX = бэктест с замороженными BTC/SOL)")
    print(X.to_string())
T.to_csv(f"{W}/analysis/seeds_pair_table.csv")
R.to_csv(f"{W}/analysis/seeds_runs.csv", index=False)
