"""
Grid-Range, фабрика f1 блок А: устойчив ли состав «убыточной группы» пар во времени и между носителями.

Плацебо группы из `group_diag.py` (Σ группы против случайных шестёрок) смещено, если группа отобрана по Σ того же узла и тех же лет:
шесть худших пар попадают в хвост по построению. Честная проверка — вне выборки отбора:
  1) ρ Спирмена Σ пар между половинами окна (2022–23 против 2024–25) и между соседними годами;
  2) «отбор на одной половине → результат на другой»: k худших пар по Σ первой половины и их Σ во второй против случайных k пар
     (перцентиль), и наоборот; пары без данных в обеих половинах исключаются;
  3) состав k худших пар у разных носителей (пересечение с заданной группой);
  4) таблица «пара × год» для группы и сумма остальных.

    python3 analytics/runs/grid_range/group_persist.py --dir analytics/runs/grid_range/out/f1_1 --tags analytics/runs/grid_range/nodes_f1_1_tags.json \
        --group HBAR BNB ZEC BTC ADA ETH [--nodes 0 1 2] [--draws 2000] [--out .../group_persist.md]
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List

import numpy as np
import pandas as pd

YEARS = [2022, 2023, 2024, 2025]
HALF_A, HALF_B = [2022, 2023], [2024, 2025]


def pivot(pr: pd.DataFrame, node: int) -> pd.DataFrame:
    """Σ узла: пара × год (NaN — пары нет в году)."""
    p = pr[pr["node"] == node].pivot_table(index="pair", columns="year", values="sum", aggfunc="sum")
    return p.reindex(columns=YEARS)


def half_sum(pv: pd.DataFrame, years: List[int]) -> pd.Series:
    """Σ за годы половины; NaN, если у пары нет ни одного года половины."""
    sub = pv[years]
    return sub.sum(axis=1, min_count=1)


def selection_test(pv: pd.DataFrame, k: int, draws: int, rng: np.random.Generator) -> Dict[str, str]:
    """k худших по Σ одной половины → их Σ в другой против случайных k пар (те же пары-кандидаты)."""
    out = {}
    a, b = half_sum(pv, HALF_A), half_sum(pv, HALF_B)
    ok = a.notna() & b.notna() & pv[HALF_A].notna().all(axis=1) & pv[HALF_B].notna().all(axis=1)
    a, b = a[ok], b[ok]
    pairs = a.index.to_numpy()
    for name, sel, res in (("отбор 2022–23 → 2024–25", a, b), ("отбор 2024–25 → 2022–23", b, a)):
        worst = sel.sort_values().index[:k]
        real = float(res[worst].sum())
        dr = np.array([res[rng.choice(pairs, size=k, replace=False)].sum() for _ in range(draws)])
        pct = 100.0 * (dr < real).mean()
        out[name] = (f"худшие {k}: {', '.join(worst)} → Σ {real:+.0f} во второй половине; случайные {k} p5 {np.percentile(dr, 5):+.0f} / "
                     f"p50 {np.percentile(dr, 50):+.0f} / p95 {np.percentile(dr, 95):+.0f}; перцентиль {pct:.0f}")
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--group", nargs="+", required=True)
    ap.add_argument("--nodes", nargs="*", type=int, default=None)
    ap.add_argument("--k", type=int, default=6)
    ap.add_argument("--draws", type=int, default=2000)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    tags = json.load(open(a.tags))
    pr = pd.read_csv(os.path.join(a.dir, "pairs.csv"))
    nodes = a.nodes if a.nodes else sorted(pr["node"].unique())
    grp = list(a.group)
    rng = np.random.default_rng(42)
    lines = [f"# Устойчивость состава убыточной группы · {a.dir}", "", f"Группа: {' '.join(grp)}; k = {a.k}; розыгрышей {a.draws}.", ""]
    lines += ["## 1. Переносимость ранга пар (ρ Спирмена Σ пар)", "",
              "| узел | вариант | 2022–23 ↔ 2024–25 | 22↔23 | 23↔24 | 24↔25 | Σ группы по годам | Σ остальных по годам | группа: пар в минусе по годам |",
              "|---|---|---:|---:|---:|---:|---|---|---|"]
    worst_sets: Dict[int, List[str]] = {}
    sel_rows = []
    for k in nodes:
        pv = pivot(pr, k)
        if pv.empty:
            continue
        a_, b_ = half_sum(pv, HALF_A), half_sum(pv, HALF_B)
        both = a_.notna() & b_.notna()
        rho_h = pd.concat([a_[both], b_[both]], axis=1).corr(method="spearman").iloc[0, 1]
        rhos = []
        for y0, y1 in ((2022, 2023), (2023, 2024), (2024, 2025)):
            m = pv[y0].notna() & pv[y1].notna()
            rhos.append(pv.loc[m, [y0, y1]].corr(method="spearman").iloc[0, 1])
        g = pv.loc[pv.index.isin(grp)]
        o = pv.loc[~pv.index.isin(grp)]
        gs = " / ".join(f"{g[y].sum():+.0f}" for y in YEARS)
        os_ = " / ".join(f"{o[y].sum():+.0f}" for y in YEARS)
        neg = " / ".join(f"{int((g[y] < 0).sum())}" for y in YEARS)
        lines.append(f"| {k} | {tags[k] if k < len(tags) else k} | {rho_h:+.2f} | {rhos[0]:+.2f} | {rhos[1]:+.2f} | {rhos[2]:+.2f} | {gs} | {os_} | {neg} |")
        tot = pv.sum(axis=1, min_count=1)
        worst_sets[k] = list(tot.sort_values().index[:a.k])
        st = selection_test(pv, a.k, a.draws, rng)
        sel_rows.append((k, st))
    lines += ["", f"## 2. Отбор худших {a.k} пар на одной половине → результат на другой (вне выборки отбора)", ""]
    for k, st in sel_rows:
        lines.append(f"- узел {k} ({tags[k] if k < len(tags) else k}):")
        for name, txt in st.items():
            lines.append(f"  - {name}: {txt}")
    lines += ["", f"## 3. Худшие {a.k} пар по Σ 2022–2025 у каждого носителя (✓ — пара из группы)", "", "| узел | худшие пары | из группы |", "|---|---|---:|"]
    for k, ws in worst_sets.items():
        lines.append(f"| {k} | {', '.join(p + (' ✓' if p in grp else '') for p in ws)} | {sum(p in grp for p in ws)} / {a.k} |")
    lines += ["", "## 4. Пара × год (Σ USDT) — группа и итог остальных", ""]
    for k in nodes:
        pv = pivot(pr, k)
        if pv.empty:
            continue
        lines += [f"**узел {k} — {tags[k] if k < len(tags) else k}**", "", "| пара | 2022 | 2023 | 2024 | 2025 | Σ |", "|---|---:|---:|---:|---:|---:|"]
        for p in grp:
            if p in pv.index:
                r = pv.loc[p]
                lines.append(f"| {p} | " + " | ".join("—" if pd.isna(r[y]) else f"{r[y]:+.0f}" for y in YEARS) + f" | {r.sum():+.0f} |")
        o = pv.loc[~pv.index.isin(grp)]
        lines.append(f"| остальные {len(o)} (Σ) | " + " | ".join(f"{o[y].sum():+.0f}" for y in YEARS) + f" | {o.sum().sum():+.0f} |")
        lines.append(f"| остальные: пар в минусе | " + " | ".join(f"{int((o[y] < 0).sum())} / {int(o[y].notna().sum())}" for y in YEARS) + " | |")
        lines.append("")
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
