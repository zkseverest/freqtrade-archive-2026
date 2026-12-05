"""Попарно: живой бот, бэктест с ML-гейтами и бэктест без гейтов (чистый PPR), по двум периодам."""
from __future__ import annotations

import glob
import json
import os
import zipfile

import numpy as np
import pandas as pd

W = "/w"
PER = {"p1": ("2026-06-23", "2026-08-24"), "p2": ("2026-08-24", "2026-09-14")}
pd.set_option("display.width", 260)
pd.set_option("display.max_rows", 200)


def load(tag: str) -> pd.DataFrame | None:
    d = f"{W}/results/{tag}"
    if not os.path.isdir(d):
        return None
    z = sorted(glob.glob(f"{d}/backtest-result-*.zip"))
    if not z:
        return None
    with zipfile.ZipFile(z[-1]) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        js = json.loads(zf.read(name))
    t = pd.DataFrame(js["strategy"]["PPRFreqAI_TC_F0nf"]["trades"])
    t["open_date"] = pd.to_datetime(t["open_date"], utc=True)
    return t.rename(columns={"profit_abs": "pnl"})


live = pd.read_csv(f"{W}/analysis/bot1_trades_final.csv")
live["open_date"] = pd.to_datetime(live["open_date"], utc=True, format="mixed")
live = live[live.is_open == 0].rename(columns={"close_profit_abs": "pnl"})

for per, (a, b) in PER.items():
    a, b = pd.Timestamp(a, tz="UTC"), pd.Timestamp(b, tz="UTC")
    ng = load(f"nogate_{per}")
    if ng is None:
        print(f"\n=== {per}: прогон без гейтов ещё не готов ===")
        continue
    ml = load(f"full_{per}")
    L = live[(live.open_date >= a) & (live.open_date < b)]
    ng = ng[(ng.open_date >= a) & (ng.open_date < b)]
    ml = ml[(ml.open_date >= a) & (ml.open_date < b)]
    rows = []
    for pair in sorted(set(ng.pair) | set(ml.pair) | set(L.pair)):
        g = ml[ml.pair == pair].pnl
        n = ng[ng.pair == pair].pnl
        l = L[L.pair == pair].pnl
        rows.append({
            "пара": pair.split("/")[0],
            "live N": len(l), "live PnL": round(l.sum(), 1),
            "с ML N": len(g), "с ML PnL": round(g.sum(), 1),
            "с ML на сделку": round(g.mean(), 2) if len(g) else np.nan,
            "без ML N": len(n), "без ML PnL": round(n.sum(), 1),
            "без ML на сделку": round(n.mean(), 2) if len(n) else np.nan,
            "отсев ML, %": round(100 * (1 - len(g) / len(n)), 0) if len(n) else np.nan,
            "Δ(с ML − без ML)": round(g.sum() - n.sum(), 1),
        })
    T = pd.DataFrame(rows).sort_values("без ML PnL")
    tot = {"пара": "ВСЕГО", "live N": T["live N"].sum(), "live PnL": round(T["live PnL"].sum(), 1),
           "с ML N": T["с ML N"].sum(), "с ML PnL": round(T["с ML PnL"].sum(), 1),
           "с ML на сделку": round(ml.pnl.mean(), 2),
           "без ML N": T["без ML N"].sum(), "без ML PnL": round(T["без ML PnL"].sum(), 1),
           "без ML на сделку": round(ng.pnl.mean(), 2),
           "отсев ML, %": round(100 * (1 - len(ml) / len(ng)), 0),
           "Δ(с ML − без ML)": round(ml.pnl.sum() - ng.pnl.sum(), 1)}
    lo, hi = PER[per]
    print(f"\n=== {per}: {lo} – {hi} ===")
    print(pd.concat([T, pd.DataFrame([tot])]).to_string(index=False))
    pos_ng = (T["без ML PnL"] > 0).sum()
    pos_ml = (T["с ML PnL"] > 0).sum()
    better = (T["Δ(с ML − без ML)"] > 0).sum()
    print(f"пар в плюсе: без ML {pos_ng}/{len(T)}, с ML {pos_ml}/{len(T)}; "
          f"ML лучше базы на {better} парах из {len(T)}")
    T.to_csv(f"{W}/analysis/nogate_pairs_{per}.csv", index=False)
