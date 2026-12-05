"""
Grid-Range, фабрика f1 блок Г: пер-парная стабильность знака узлов — пары в плюсе за окно, пары в плюсе в ≥ 3 из 4 лет (среди пар со всеми 4 годами),
пара-лет в минусе, минусовые пары; доля Σ топ-пары (концентрация).

    python3 analytics/runs/grid_range/pair_stability.py --dir analytics/runs/grid_range/out/f1_8 --tags analytics/runs/grid_range/nodes_f1_8_tags.json [--out ...md]
"""
from __future__ import annotations

import argparse
import json
import os

import pandas as pd

YEARS = [2022, 2023, 2024, 2025]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    tags = json.load(open(a.tags))
    pr = pd.read_csv(os.path.join(a.dir, "pairs.csv"))
    lines = [f"# Стабильность знака по парам · {a.dir}", "",
             "| узел | вариант | пар в плюсе за окно | пар с 4 годами в плюсе ≥ 3 лет | пара-лет в минусе | доля Σ топ-пары | пары в минусе (Σ) |",
             "|---|---|---:|---:|---:|---:|---|"]
    for k in sorted(pr["node"].unique()):
        p = pr[pr["node"] == k].pivot_table(index="pair", columns="year", values="sum", aggfunc="sum").reindex(columns=YEARS)
        tot = p.sum(axis=1, min_count=1)
        full = p.dropna()
        stable = int(((full > 0).sum(axis=1) >= 3).sum())
        py_neg = int((p < 0).sum().sum())
        py_all = int(p.notna().sum().sum())
        top = float(tot.max() / tot[tot > 0].sum()) if (tot > 0).any() else float("nan")
        neg = tot[tot < 0].sort_values()
        lines.append(f"| {k} | {tags[k] if k < len(tags) else k} | {int((tot > 0).sum())} / {len(tot)} | {stable} / {len(full)} | {py_neg} / {py_all} | "
                     f"{100 * top:.0f} % | {', '.join(f'{i} {v:+.0f}' for i, v in neg.items())} |")
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
