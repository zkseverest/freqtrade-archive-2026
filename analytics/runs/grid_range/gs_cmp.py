"""
Grid 1h / 4h, часть 4: регрессия после правок `gs_stand.py` — сделки узлов двух прогонов совпадают побайтно по общим колонкам (сортировка пара · вход · сторона).
    python analytics/runs/grid_range/gs_cmp.py s_2c1:2=s_3a1:1 s_1a:0=s_3a1:0
"""
from __future__ import annotations

import os
import sys

import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range/out"


def load(spec: str) -> pd.DataFrame:
    run, node = spec.split(":")
    t = pd.read_feather(os.path.join(BASE, run, "trades.feather"))
    return t[t["node"] == int(node)]


def main() -> None:
    bad = 0
    for pair in sys.argv[1:]:
        a_s, b_s = pair.split("=")
        a, b = load(a_s), load(b_s)
        cols = [c for c in a.columns if c in b.columns and c != "node"]
        a = a[cols].sort_values(["pair", "open", "side"], kind="mergesort").reset_index(drop=True)
        b = b[cols].sort_values(["pair", "open", "side"], kind="mergesort").reset_index(drop=True)
        ok = a.equals(b)
        bad += not ok
        print(f"CMP {a_s} ↔ {b_s}: N {len(a)} / {len(b)}, Σ {a['pnl'].sum():.4f} / {b['pnl'].sum():.4f} → {'OK' if ok else 'РАЗЛИЧИЕ'}")
    print(f"CMP итог: различий {bad}")


if __name__ == "__main__":
    main()
