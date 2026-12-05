"""
Grid-Range m5 (бриф §13): регрессия стенда после правок m5 — сделки нового прогона = эталона бит-в-бит (все колонки эталона).

    bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m5_check.py --a m2_s --b m5_rg_s
"""
from __future__ import annotations

import argparse
import os

import pandas as pd

OUT = "/home/dev/trade/analytics/runs/grid_range/out"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True)
    ap.add_argument("--b", required=True)
    a = ap.parse_args()
    ta = pd.read_feather(os.path.join(OUT, a.a, "trades.feather"))
    tb = pd.read_feather(os.path.join(OUT, a.b, "trades.feather"))
    cols = list(ta.columns)
    missing = [c for c in cols if c not in tb.columns]
    if missing:
        print(f"нет колонок {missing}")
        print("STAND_REG_FAIL")
        return
    tb = tb[cols]
    same = len(ta) == len(tb) and ta.reset_index(drop=True).equals(tb.reset_index(drop=True))
    print(f"{a.a}: {len(ta)} сделок, Σ {ta['pnl'].sum():.6f}; {a.b}: {len(tb)} сделок, Σ {tb['pnl'].sum():.6f}")
    if not same and len(ta) == len(tb):
        diff = (ta.reset_index(drop=True) != tb.reset_index(drop=True)).any(axis=0)
        print("различаются колонки:", list(diff[diff].index))
    print("STAND_REG_OK" if same else "STAND_REG_FAIL")


if __name__ == "__main__":
    main()
