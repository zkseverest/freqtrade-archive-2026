"""
Grid-Range R5: таблица узлов по тегам (nodes_R5_tags.json) из summary.csv стенда: PF по годам, мин, Σ, N, стоп %, ног/сделку, maxDD; группы A/B/C.

    python3 r5_report.py --dir analytics/runs/grid_range/out/R5 --tags analytics/runs/grid_range/nodes_R5_tags.json [--out .../R5/report.md]
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--years", nargs="*", type=int, default=[2022, 2023, 2024, 2025])
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    tags = json.load(open(a.tags))
    s = pd.read_csv(os.path.join(a.dir, "summary.csv"))
    s = s[s["side"] == "both"]
    lines = [f"# R5 · {a.dir}", "", "| узел | вариант | PF 2022 / 23 / 24 / 25 | мин | лет ≥ 1 | Σ | N | стоп % | ног | maxDD |", "|---|---|---|---:|---:|---:|---:|---:|---:|---:|"]
    group = None
    for k, tag in enumerate(tags):
        g = tag.split(":")[0]
        if g != group:
            group = g
            lines.append(f"| | **группа {g}** | | | | | | | | |")
        sk = s[s["node"] == k]
        pfs = []
        for y in a.years:
            v = sk[sk["year"].astype(str) == str(y)]["PF"]
            pfs.append(float(v.iloc[0]) if len(v) and pd.notna(v.iloc[0]) else np.nan)
        al = sk[sk["year"] == "all"]
        if al.empty or int(al["N"].iloc[0]) == 0:
            lines.append(f"| {k} | {tag} | нет сделок | | | | | | | |")
            continue
        al = al.iloc[0]
        lines.append(f"| {k} | {tag} | {' / '.join(f'{v:.2f}' for v in pfs)} | {np.nanmin(pfs):.2f} | {sum(1 for v in pfs if v >= 1)} | {al['sum']:.0f} | {int(al['N'])} | "
                     f"{al['stop_share']:.0f} | {al['legs']:.2f} | {al['maxDD']:.0f} |")
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
