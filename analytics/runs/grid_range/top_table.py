"""
Grid-Range: сводная таблица лучших модификаций по годам (формат пользователя 13.10): в ячейке года — Σ USDT / PF / N; отдельно Σ за все годы, PF средний по годам,
PF минимальный; строка с 2026 (январь–сентябрь) как прогон вне выборки отбора.

    python3 top_table.py --dir analytics/runs/grid_range/out/top10_2026 --tags analytics/runs/grid_range/nodes_top10_tags.json [--out .../top10_2026/table.md]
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
    ap.add_argument("--years", nargs="*", type=int, default=[2022, 2023, 2024, 2025, 2026])
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    tags = json.load(open(a.tags))
    s = pd.read_csv(os.path.join(a.dir, "summary.csv"))
    s = s[s["side"] == "both"]
    rows = []
    for k, tag in enumerate(tags):
        sk = s[s["node"] == k]
        cells, pfs, sums, ns = [], [], [], []
        for y in a.years:
            v = sk[sk["year"].astype(str) == str(y)]
            if v.empty or int(v["N"].iloc[0]) == 0:
                cells.append("—")
                continue
            v = v.iloc[0]
            pf = float(v["PF"]) if pd.notna(v["PF"]) else np.nan
            cells.append(f"{v['sum']:+.0f} / {pf:.2f} / {int(v['N'])}")
            pfs.append(pf)
            sums.append(float(v["sum"]))
            ns.append(int(v["N"]))
        al = sk[sk["year"] == "all"].iloc[0]
        rows.append({"k": k, "tag": tag, "cells": cells, "sum": sum(sums), "pf_avg": float(np.nanmean(pfs)) if pfs else np.nan,
                     "pf_min": float(np.nanmin(pfs)) if pfs else np.nan, "N": sum(ns), "dd": float(al["maxDD"]), "legs": float(al["legs"])})
    rows.sort(key=lambda r: -r["pf_min"])
    hdr = "| № | модификация | " + " | ".join(f"{y}{' (янв–сен)' if y == 2026 else ''}" for y in a.years) + " | Σ USDT | PF ср | PF мин | N | maxDD |"
    lines = [f"# Топ-10 модификаций · 36 пар · стенд (комиссия 0.06 % × 2, проскальзывание 0.02 % × 2, фандинг) · стейк 100 × плечо 3 на ногу", "",
             "Ячейка года: Σ USDT / PF / сделок. Σ, PF ср, PF мин — по годам таблицы (2022–2026); 2026 — январь–сентябрь, прогон вне выборки отбора.", "",
             hdr, "|---|---|" + "---|" * len(a.years) + "---:|---:|---:|---:|---:|"]
    for i, r in enumerate(rows, 1):
        lines.append(f"| {i} | {r['tag']} | " + " | ".join(r["cells"]) + f" | {r['sum']:+.0f} | {r['pf_avg']:.2f} | {r['pf_min']:.2f} | {r['N']} | {r['dd']:.0f} |")
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
