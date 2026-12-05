"""
Grid 1h, часть 7, цикл 2 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.6 п. 3, «регрессия ключ выкл. = часть 5 побайтно»): сделки двух прогонов freqtrade
(zip) — сравнение по (пара, сторона, время входа, длительность, P&L до 1e-6, причина); FT_REG_OK — наборы совпали целиком, иначе FT_REG_DIFF с числом расхождений.
    python analytics/runs/grid_range/ge_ftreg.py --a backtest_results/grid_1h4h_p7/ge_R0.zip --b backtest_results/grid_1h4h_p5/gc_K4b.zip --label "…" --out out/e_20/ft_reg.txt
"""
from __future__ import annotations

import argparse
import os

import pandas as pd

from analytics.runs.grid_range.gp_concur import BASE, load_series


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True)
    ap.add_argument("--b", required=True)
    ap.add_argument("--label", default="")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    _, ta = load_series(f"a=zip:{a.a}")
    _, tb = load_series(f"b=zip:{a.b}")
    key = ["pair", "side", "open"]
    m = ta.merge(tb, on=key, how="outer", suffixes=("_a", "_b"), indicator=True)
    both = m[m["_merge"] == "both"]
    same = both[(abs(both["pnl_a"] - both["pnl_b"]) < 1e-6) & (abs(both["dur_h_a"].astype(float) - both["dur_h_b"].astype(float)) < 1e-9)
                & (both["reason_a"].astype(str) == both["reason_b"].astype(str))]
    only_a, only_b = int((m["_merge"] == "left_only").sum()), int((m["_merge"] == "right_only").sum())
    ok = only_a == 0 and only_b == 0 and len(same) == len(both) == len(ta) == len(tb)
    line = (f"FT_REG {a.label}: {'FT_REG_OK' if ok else 'FT_REG_DIFF'} (сделок {len(ta)} / {len(tb)}; только слева {only_a}, только справа {only_b}; "
            f"общих {len(both)}, совпали P&L / длительность / причина {len(same)}; Σ {ta['pnl'].sum():.2f} / {tb['pnl'].sum():.2f})")
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    with open(os.path.join(BASE, a.out), "a") as f:
        f.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
