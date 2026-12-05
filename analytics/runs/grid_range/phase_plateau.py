"""
Grid-Range, фабрика f1: плато × 2 оси по двухфазному критерию — для каждого узла мин PF по 8 «фаза × год» (фазы 0 и +1 ч), Σ в каждой фазе.
Теги «K|ось1×ось2|x|y» — матрицы; теги «имя|ось|параметр|значение» — список.

    python3 analytics/runs/grid_range/phase_plateau.py --dir0 .../out/f1_r0 --dir1 .../out/f1_r1 --tags .../nodes_f1_14_tags.json [--out ...md]
"""
from __future__ import annotations

import argparse
import json
import os
from collections import defaultdict

import numpy as np
import pandas as pd

YEARS = ["2022", "2023", "2024", "2025"]


def stats(s: pd.DataFrame, k: int):
    sk = s[s["node"] == k]
    pfs = [float(sk.loc[sk["year"] == y, "PF"].iloc[0]) if (sk["year"] == y).any() else np.nan for y in YEARS]
    al = sk[sk["year"] == "all"].iloc[0]
    return pfs, float(al["sum"]), float(al["maxDD"]), int(al["N"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir0", required=True)
    ap.add_argument("--dir1", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    tags = json.load(open(a.tags))
    ss = []
    for d in (a.dir0, a.dir1):
        s = pd.read_csv(os.path.join(d, "summary.csv"))
        s = s[s["side"] == "both"].copy()
        s["year"] = s["year"].astype(str)
        ss.append(s)
    cells = defaultdict(dict)
    rows = []
    for k, tag in enumerate(tags):
        name, axes, x, y = tag.split("|")
        (p0, s0, d0, n0), (p1, s1, d1, n1) = stats(ss[0], k), stats(ss[1], k)
        mn = float(np.nanmin(p0 + p1))
        if "×" in axes:
            cells[(name, axes)][(x, y)] = (mn, s0, s1, d0, d1)
        else:
            rows.append((name, x, y, p0, p1, s0, s1, d0, d1, n0, mn))
    lines = [f"# Плато по двум фазам · {os.path.basename(a.dir0)} / {os.path.basename(a.dir1)}", "",
             "Ячейка: мин PF по 8 «фаза × год» · Σ фаза 0 / фаза +1 (тыс.) · maxDD фаза 0 / +1; ✓ — PF ≥ 1.2 во всех годах обеих фаз.", ""]
    for (name, axes), cl in cells.items():
        ax1, ax2 = axes.split("×")
        xs = sorted({k[0] for k in cl}, key=float)
        ys = sorted({k[1] for k in cl}, key=float)
        ok = sum(1 for v in cl.values() if v[0] >= 1.2)
        lines += [f"**{name}: {ax1} × {ax2}** — ячеек ✓: {ok} / {len(cl)} (центр, если не пересчитан, — узел из f1·12 ✓)", "",
                  f"| {ax1} \\ {ax2} | " + " | ".join(ys) + " |", "|---|" + "---|" * len(ys)]
        for x in xs:
            r = []
            for y in ys:
                v = cl.get((x, y))
                r.append("центр" if v is None else f"{v[0]:.2f}{' ✓' if v[0] >= 1.2 else ''} · {v[1] / 1000:+.1f} / {v[2] / 1000:+.1f} · {v[3]:.0f} / {v[4]:.0f}")
            lines.append(f"| {x} | " + " | ".join(r) + " |")
        lines.append("")
    if rows:
        lines += ["| узел | ось = значение | фаза 0: PF 22 / 23 / 24 / 25 | фаза +1 ч: PF | Σ 0 / +1 | DD 0 / +1 | N | мин 8 |", "|---|---|---|---|---|---|---:|---:|"]
        for name, x, y, p0, p1, s0, s1, d0, d1, n0, mn in rows:
            lines.append(f"| {name} | {x} = {y} | {' / '.join(f'{v:.2f}' for v in p0)} | {' / '.join(f'{v:.2f}' for v in p1)} | {s0:+.0f} / {s1:+.0f} | "
                         f"{d0:.0f} / {d1:.0f} | {n0} | {mn:.2f}{' ✓' if mn >= 1.2 else ''} |")
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
