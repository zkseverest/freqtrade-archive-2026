"""
Grid-Range, фабрика f1 блок Г: результат узла по часу входа (UTC, open бара ТФ после сигнального) — проверка привязки эджа к фазе суток
(джиттер фазы бара 2h на 1 ч ломает результат, f1·10). Часы фандинга Binance — 00 / 08 / 16 UTC.

    bash runs/run_py.sh analytics/runs/grid_range/hour_breakdown.py --trades analytics/runs/grid_range/out/f1_j0/trades.feather --nodes 0 1 2 \
        --out analytics/runs/grid_range/out/f1_j0/hours.md
"""
from __future__ import annotations

import argparse
import os

import pandas as pd


def pf(x: pd.Series) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else float("inf")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--trades", required=True)
    ap.add_argument("--nodes", nargs="+", type=int, required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    t = pd.read_feather(a.trades)
    t["open"] = pd.to_datetime(t["open"], utc=True)
    t["h"] = t["open"].dt.hour
    lines = [f"# Результат по часу входа (UTC) · {os.path.basename(os.path.dirname(a.trades))}", ""]
    for k in a.nodes:
        tk = t[t["node"] == k]
        lines += [f"**узел {k}** — N {len(tk)}, Σ {tk['pnl'].sum():+.0f}", "", "| час входа | N | Σ | PF | WR | Σ лонг | Σ шорт |", "|---:|---:|---:|---:|---:|---:|---:|"]
        for h, g in tk.groupby("h"):
            lines.append(f"| {h:02d} | {len(g)} | {g['pnl'].sum():+.0f} | {pf(g['pnl']):.2f} | {100 * (g['pnl'] > 0).mean():.0f} % | "
                         f"{g.loc[g['side'] == 1, 'pnl'].sum():+.0f} | {g.loc[g['side'] == -1, 'pnl'].sum():+.0f} |")
        fund = tk["h"].isin([0, 8, 16])
        lines += ["", f"входы в 00 / 08 / 16 UTC (сразу после фандинга): N {int(fund.sum())}, Σ {tk.loc[fund, 'pnl'].sum():+.0f}, PF {pf(tk.loc[fund, 'pnl']):.2f}; "
                  f"остальные часы: N {int((~fund).sum())}, Σ {tk.loc[~fund, 'pnl'].sum():+.0f}, PF {pf(tk.loc[~fund, 'pnl']):.2f}", ""]
    text = "\n".join(lines)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
