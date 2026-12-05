"""
Grid-Range, фабрика f1: двухфазная сводка — один набор узлов, посчитанный на свечах 2h чётной фазы (GRID_PHASE 0) и сдвинутых на 1 ч (GRID_PHASE 1).
Строка: PF по годам в каждой фазе, мин PF по 8 «фаза × год», Σ и maxDD в каждой фазе; ✓ — PF ≥ 1.2 во всех годах обеих фаз.

    python3 analytics/runs/grid_range/phase_pair.py --dir0 .../out/f1_q0 --dir1 .../out/f1_q1 --tags .../nodes_f1_13_tags.json [--out ...md]
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd

YEARS = ["2022", "2023", "2024", "2025"]


def load(d: str) -> pd.DataFrame:
    s = pd.read_csv(os.path.join(d, "summary.csv"))
    s = s[s["side"] == "both"].copy()
    s["year"] = s["year"].astype(str)
    return s


def row(s: pd.DataFrame, k: int):
    sk = s[s["node"] == k]
    pfs = [float(sk.loc[sk["year"] == y, "PF"].iloc[0]) if (sk["year"] == y).any() else np.nan for y in YEARS]
    al = sk[sk["year"] == "all"]
    if al.empty or int(al["N"].iloc[0]) == 0:
        return pfs, 0.0, 0.0, 0
    al = al.iloc[0]
    return pfs, float(al["sum"]), float(al["maxDD"]), int(al["N"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir0", required=True)
    ap.add_argument("--dir1", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    tags = json.load(open(a.tags))
    s0, s1 = load(a.dir0), load(a.dir1)
    lines = [f"# Две фазы свечей 2h · {os.path.basename(a.dir0)} / {os.path.basename(a.dir1)}", "",
             "| узел | вариант | фаза 0: PF 22 / 23 / 24 / 25 · Σ · N · DD | фаза +1 ч: PF · Σ · N · DD | мин PF (8) | Σ мин из фаз | ✓ |",
             "|---|---|---|---|---:|---:|---|"]
    for k, tag in enumerate(tags):
        p0, sm0, d0, n0 = row(s0, k)
        p1, sm1, d1, n1 = row(s1, k)
        mn = np.nanmin(p0 + p1) if n0 and n1 else np.nan
        ok = "✓" if np.isfinite(mn) and mn >= 1.2 else ""
        lines.append(f"| {k} | {tag} | {' / '.join(f'{x:.2f}' for x in p0)} · {sm0:+.0f} · {n0} · {d0:.0f} | "
                     f"{' / '.join(f'{x:.2f}' for x in p1)} · {sm1:+.0f} · {n1} · {d1:.0f} | {mn:.2f} | {min(sm0, sm1):+.0f} | {ok} |")
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
