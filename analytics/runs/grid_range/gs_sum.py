"""
Grid 1h / 4h, часть 4: компактная сводка директора по отчётам gs_report (CSV) и плацебо gs_plc — узел × сторона: PF по годам, ср / мин, ориентиры, USDT/год, N/год,
K2′, ось 10 / 26, лет PF > p95 плацебо, издержки / валовая, 2026. Лёгкое чтение CSV (локально).
    python3 analytics/runs/grid_range/gs_sum.py out/s_3 s_3a1 s_3a9 [--plc placebo_filter] [--sides both,short] [--min-ax 3]
"""
from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
SM = {"обе": "both", "лонг": "long", "шорт": "short"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("dir")
    ap.add_argument("tags", nargs="+")
    ap.add_argument("--plc", nargs="*", default=[])
    ap.add_argument("--sides", default="both,long,short")
    ap.add_argument("--min-ax", type=int, default=-1, help="печатать только узлы с осью ≥ N на 10 и на 26 (обе стороны), узел 0 — всегда")
    a = ap.parse_args()
    d = os.path.join(BASE, a.dir)
    pl = pd.concat([pd.read_csv(os.path.join(d, f"{p}.csv")) for p in a.plc]) if a.plc else pd.DataFrame()
    if len(pl):
        pl["side_en"] = pl["side"].map(SM)
    sides = a.sides.split(",")
    for t in a.tags:
        r = pd.read_csv(os.path.join(d, f"report_{t}.csv"))
        print("=====", t)
        keep = set()
        for _, x in r[r["side"] == "both"].iterrows():
            if x["node"] == 0 or (np.isfinite(x.get("axis_10", np.nan)) and x["axis_10"] >= a.min_ax and x["axis_26"] >= a.min_ax):
                keep.add(int(x["node"]))
        for _, x in r.iterrows():
            if int(x["node"]) not in keep or x["side"] not in sides or not np.isfinite(x.get("usd_y_36", np.nan)):
                continue
            pa = -1
            if len(pl):
                p = pl[(pl["run"] == t) & (pl["node"] == x["node"]) & (pl["side_en"] == x["side"])]
                pa = int(p["years_pf_above"].iloc[0]) if len(p) else -1
            lab = str(x["label"]).split(" — ")[-1][:44]
            print(f"#{int(x['node']):2d} {lab:44s} {x['side'][:2]} PF {x['PF2022_36']:.2f}/{x['PF2023_36']:.2f}/{x['PF2024_36']:.2f}/{x['PF2025_36']:.2f} "
                  f"{x['PFavg_36']:.2f}/{x['PFmin_36']:.2f} {'O' if x['orient'] else '.'} ${x['usd_y_36']:+6.0f} N{x['N_y_36']:5.0f} K2e {x['ret_K2e_36']:5.1f} "
                  f"ax {int(x['axis_10'])}/{int(x['axis_26'])} plc {pa} c{x['cost_share_36']:4.0f} 26 {x['S2026_36']:+6.0f}")


if __name__ == "__main__":
    main()
