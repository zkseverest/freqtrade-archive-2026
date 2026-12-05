"""
Grid-Range, фабрика f1: два узла стенда как два бота одного портфеля (разные входы — разные убыточные пары, f1·1 / f1·8).
Месячные P&L и их корреляция, Σ и PF по годам у каждого и у суммы, maxDD по дневному equity (день открытия сделки, как summary стенда),
пик маржи по максимальному стейку открытых сделок (оценка сверху: ноги считаются открытыми с первого входа).

    bash runs/run_py.sh analytics/runs/grid_range/combo_fit.py --trades analytics/runs/grid_range/out/f1_8/trades.feather --a 1 --b 3 \
        --names K2 K4 --out analytics/runs/grid_range/out/f1_8/combo_K2_K4.md
"""
from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd

YEARS = [2022, 2023, 2024, 2025]


def pf(x: pd.Series) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else float("inf")


def dd(t: pd.DataFrame) -> float:
    d = t.groupby(t["open"].dt.floor("D"))["pnl"].sum().sort_index().cumsum()
    return float((d.cummax().clip(lower=0) - d).max()) if len(d) else 0.0


def peak_margin(t: pd.DataFrame) -> float:
    """Пик суммарного стейка открытых сделок (стейк — максимальный за сделку, маржа = стейк)."""
    ev = pd.concat([pd.DataFrame({"t": t["open"], "d": t["stake_max"]}),
                    pd.DataFrame({"t": t["open"] + pd.to_timedelta(t["dur_h"], unit="h"), "d": -t["stake_max"]})])
    ev = ev.sort_values(["t", "d"])
    return float(ev["d"].cumsum().max())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--trades", required=True)
    ap.add_argument("--a", type=int, required=True)
    ap.add_argument("--b", type=int, required=True)
    ap.add_argument("--names", nargs=2, default=["A", "B"])
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    t = pd.read_feather(a.trades)
    t["open"] = pd.to_datetime(t["open"], utc=True)
    ta, tb = t[t["node"] == a.a].copy(), t[t["node"] == a.b].copy()
    tc = pd.concat([ta, tb], ignore_index=True)
    ma = ta.groupby(ta["open"].dt.strftime("%Y-%m"))["pnl"].sum()
    mb = tb.groupby(tb["open"].dt.strftime("%Y-%m"))["pnl"].sum()
    idx = sorted(set(ma.index) | set(mb.index))
    ma, mb = ma.reindex(idx, fill_value=0.0), mb.reindex(idx, fill_value=0.0)
    corr = float(np.corrcoef(ma.values, mb.values)[0, 1])
    na, nb = a.names
    lines = [f"# Два узла как портфель: {na} (узел {a.a}) + {nb} (узел {a.b}) · {os.path.basename(os.path.dirname(a.trades))}", "",
             f"Месяцев {len(idx)}; корреляция месячных P&L **{corr:+.2f}**; месяцев, когда оба в минусе: {int(((ma < 0) & (mb < 0)).sum())}; "
             f"{na} < 0 и {nb} > 0: {int(((ma < 0) & (mb > 0)).sum())}; худший месяц {na} {ma.min():+.0f}, {nb} {mb.min():+.0f}, сумма {(ma + mb).min():+.0f}.", "",
             "| | " + " | ".join(f"{y} Σ / PF" for y in YEARS) + " | Σ | maxDD | пик маржи (оценка) | Σ / maxDD |", "|---|" + "---:|" * (len(YEARS) + 4)]
    for nm, tt in ((na, ta), (nb, tb), (f"{na} + {nb}", tc)):
        cells = [f"{tt.loc[tt['year'] == y, 'pnl'].sum():+.0f} / {pf(tt.loc[tt['year'] == y, 'pnl']):.2f}" for y in YEARS]
        s, d = tt["pnl"].sum(), dd(tt)
        lines.append(f"| {nm} | " + " | ".join(cells) + f" | {s:+.0f} | {d:.0f} | {peak_margin(tt):.0f} | {s / d if d > 0 else float('nan'):.1f} |")
    text = "\n".join(lines)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
