"""
Grid-Range, фабрика f1 блок Г: «персистентность ранга» узлов внутри IS — ранжирование узлов по 2022–2023 против 2024–2025
(ρ Спирмена ≥ 0.5 — порядок узлов переносится между половинами окна; иначе выбор лучшего узла по всему окну — подгонка под половину).

Мерки на узел и половину: Σ USDT, PF половины (Σ выигрышей / Σ проигрышей по годам половины ≈ из summary по годам: средний PF лет), мин PF лет.
Узлы с N < --min-n сделок за окно пропускаются (редкие узлы шумят).

    python3 analytics/runs/grid_range/rank_persist.py --dirs analytics/runs/grid_range/out/R5 analytics/runs/grid_range/out/R6 ... [--min-n 300] [--out ...md]
"""
from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd

HALF_A, HALF_B = [2022, 2023], [2024, 2025]


def load(d: str, min_n: int) -> pd.DataFrame:
    s = pd.read_csv(os.path.join(d, "summary.csv"))
    s = s[s["side"] == "both"].copy()
    s["year"] = s["year"].astype(str)
    rows = []
    for k, g in s.groupby("node"):
        al = g[g["year"] == "all"]
        if al.empty or int(al["N"].iloc[0]) < min_n:
            continue
        rec = {"dir": os.path.basename(d.rstrip("/")), "node": int(k), "N": int(al["N"].iloc[0])}
        for nm, half in (("A", HALF_A), ("B", HALF_B)):
            gy = g[g["year"].isin([str(y) for y in half])]
            if len(gy) < len(half) or gy["N"].min() == 0:
                rec = None
                break
            rec[f"sum_{nm}"] = float(gy["sum"].sum())
            rec[f"pf_{nm}"] = float(gy["PF"].mean())
            rec[f"pfmin_{nm}"] = float(gy["PF"].min())
        if rec:
            rows.append(rec)
    return pd.DataFrame(rows)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dirs", nargs="+", required=True)
    ap.add_argument("--min-n", type=int, default=300)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    df = pd.concat([load(d, a.min_n) for d in a.dirs], ignore_index=True)
    lines = [f"# Персистентность ранга узлов 2022–23 → 2024–25 · узлов {len(df)} (N ≥ {a.min_n})", "",
             "| набор | узлов | ρ Σ | ρ PF ср | ρ PF мин | топ-10 % по A: доля в топ-25 % по B |", "|---|---:|---:|---:|---:|---:|"]

    def block(name: str, d: pd.DataFrame) -> None:
        if len(d) < 5:
            return
        r_sum = d[["sum_A", "sum_B"]].corr(method="spearman").iloc[0, 1]
        r_pf = d[["pf_A", "pf_B"]].corr(method="spearman").iloc[0, 1]
        r_min = d[["pfmin_A", "pfmin_B"]].corr(method="spearman").iloc[0, 1]
        k10 = max(1, int(round(0.10 * len(d))))
        top_a = set(d.sort_values("pf_A", ascending=False).index[:k10])
        top_b = set(d.sort_values("pf_B", ascending=False).index[:max(1, int(round(0.25 * len(d))))])
        lines.append(f"| {name} | {len(d)} | {r_sum:+.2f} | {r_pf:+.2f} | {r_min:+.2f} | {len(top_a & top_b)} / {k10} |")

    block("все", df)
    for dname, g in df.groupby("dir"):
        block(dname, g)
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
