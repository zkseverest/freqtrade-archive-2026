"""
Grid-Range: длины хода против издержек (указание пользователя 12.10: ход 0.2–0.3 % неинтересен при комиссии 0.1 %).
По сделкам узла стенда (trades.feather, поле move_pct — ход базовой ноги в %, atr_pct — ATR14 / цена на входе в %):
на пару — медиана ATR %, медиана |хода| по выходам «средняя», доля сделок с |ход| < 0.3 %, доля издержек (0.16 % круг: комиссия 0.06 % × 2 +
проскальзывание 0.02 % × 2) в медианном ходе выигрыша; по годам — то же для пула.

    bash runs/run_py.sh analytics/runs/grid_range/cost_table.py --trades analytics/runs/grid_range/out/<tag>/trades.feather [--node 0] \
        --out analytics/runs/grid_range/out/<tag>/cost_table.md
"""
from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd

COST_PCT = 0.16   # круг: комиссия 0.06 % × 2 + проскальзывание 0.02 % × 2
FEE_ONLY = 0.12


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--trades", required=True)
    ap.add_argument("--node", type=int, default=0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    t = pd.read_feather(a.trades)
    t = t[t["node"] == a.node].copy()
    t["absmove"] = t["move_pct"].abs()
    win = t[t["reason"] == "mean"]
    lines = [f"# Ход против издержек · узел {a.node} · сделок {len(t)}", "",
             f"Круг издержек {COST_PCT:.2f} % (комиссия {FEE_ONLY:.2f} % + проскальзывание 0.04 %). Ход базовой ноги = |выход / вход − 1|.", "",
             "## По парам (сортировка по медиане ATR %)", "",
             "| пара | N | ATR % медиана | ход «средняя» медиана % | ход «стоп» медиана % | доля сделок |ход| < 0.3 % | издержки / ход выигрыша | Σ USDT |",
             "|---|---:|---:|---:|---:|---:|---:|---:|"]
    rows = []
    for pair, g in t.groupby("pair"):
        gw = g[g["reason"] == "mean"]
        gs = g[g["reason"] == "stop"]
        mw = float(gw["absmove"].median()) if len(gw) else np.nan
        rows.append({"pair": pair, "N": len(g), "atr": float(g["atr_pct"].median()), "mw": mw, "ms": float(gs["absmove"].median()) if len(gs) else np.nan,
                     "small": 100 * float((g["absmove"] < 0.3).mean()), "cost": 100 * COST_PCT / mw if mw and mw > 0 else np.nan, "sum": float(g["pnl"].sum())})
    for r in sorted(rows, key=lambda x: x["atr"]):
        lines.append(f"| {r['pair']} | {r['N']} | {r['atr']:.2f} | {r['mw']:.2f} | {r['ms']:.2f} | {r['small']:.1f} % | {r['cost']:.0f} % | {r['sum']:.0f} |")
    lines += ["", "## По годам (пул)", "", "| год | N | ATR % медиана | ход «средняя» медиана % | доля |ход| < 0.3 % | издержки / ход выигрыша | Σ без издержек | издержки Σ | Σ |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for y, g in t.groupby("year"):
        gw = g[g["reason"] == "mean"]
        mw = float(gw["absmove"].median()) if len(gw) else np.nan
        legs = g["entries"].sum()
        cost_sum = legs * 300.0 * COST_PCT / 100.0
        lines.append(f"| {y} | {len(g)} | {g['atr_pct'].median():.2f} | {mw:.2f} | {100 * (g['absmove'] < 0.3).mean():.1f} % | {100 * COST_PCT / mw if mw else np.nan:.0f} % | "
                     f"{g['pnl'].sum() + cost_sum:.0f} | {cost_sum:.0f} | {g['pnl'].sum():.0f} |")
    # связь ATR % и результата: квинтили ATR % на входе
    lines += ["", "## Квинтили ATR % на входе (пул, все годы)", "", "| квинтиль ATR % | диапазон | N | WR | Σ USDT | PF | медиана |ход| % |", "|---|---|---:|---:|---:|---:|---:|"]
    t["q"] = pd.qcut(t["atr_pct"], 5, labels=False, duplicates="drop")
    for qv, g in t.groupby("q"):
        gp = g["pnl"]
        pf = gp[gp > 0].sum() / max(1e-9, -gp[gp < 0].sum())
        lines.append(f"| {int(qv) + 1} | {g['atr_pct'].min():.2f}–{g['atr_pct'].max():.2f} | {len(g)} | {100 * (gp > 0).mean():.1f} % | {gp.sum():.0f} | {pf:.2f} | {g['absmove'].median():.2f} |")
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out, "w").write("\n".join(lines))
    print("\n".join(lines))


if __name__ == "__main__":
    main()
