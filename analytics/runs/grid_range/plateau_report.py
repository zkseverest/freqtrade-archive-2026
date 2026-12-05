"""
Grid-Range, фабрика f1 блок Г: матрицы плато × 2 оси вокруг кандидатов (теги «K|ось1×ось2|x|y» из make_nodes_f1.py round_7).
Ячейка: мин PF по годам / Σ (тыс.) / maxDD; итог — доля ячеек с PF ≥ 1.2 во всех годах.

    python3 analytics/runs/grid_range/plateau_report.py --dir analytics/runs/grid_range/out/f1_7 --tags analytics/runs/grid_range/nodes_f1_7_tags.json [--out ...md]
"""
from __future__ import annotations

import argparse
import json
import os
from collections import defaultdict

import numpy as np
import pandas as pd

YEARS = ["2022", "2023", "2024", "2025"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    tags = json.load(open(a.tags))
    s = pd.read_csv(os.path.join(a.dir, "summary.csv"))
    s = s[s["side"] == "both"].copy()
    s["year"] = s["year"].astype(str)
    cells = defaultdict(dict)
    for k, tag in enumerate(tags):
        name, axes, x, y = tag.split("|")
        sk = s[s["node"] == k]
        pfs = [float(sk.loc[sk["year"] == yy, "PF"].iloc[0]) if (sk["year"] == yy).any() else np.nan for yy in YEARS]
        al = sk[sk["year"] == "all"].iloc[0]
        cells[(name, axes)][(x, y)] = (np.nanmin(pfs), float(al["sum"]), float(al["maxDD"]), pfs)
    lines = [f"# Плато × 2 оси · {a.dir}", "", "Ячейка: мин PF по годам · Σ тыс. · maxDD; ✓ — PF ≥ 1.2 во всех годах.", ""]
    for (name, axes), cl in cells.items():
        ax1, ax2 = axes.split("×")
        xs = sorted({k[0] for k in cl}, key=float)
        ys = sorted({k[1] for k in cl}, key=float)
        ok = sum(1 for v in cl.values() if v[0] >= 1.2)
        lines += [f"**{name}: {ax1} × {ax2}** — ячеек с PF ≥ 1.2 ∀ год: {ok} / {len(cl)} (центр — кандидат; в второй сетке центр не пересчитан)", "",
                  f"| {ax1} \\ {ax2} | " + " | ".join(ys) + " |", "|---|" + "---|" * len(ys)]
        for x in xs:
            row = []
            for y in ys:
                v = cl.get((x, y))
                row.append("центр" if v is None else f"{v[0]:.2f}{' ✓' if v[0] >= 1.2 else ''} · {v[1] / 1000:+.1f} · {v[2]:.0f}")
            lines.append(f"| {x} | " + " | ".join(row) + " |")
        lines.append("")
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
