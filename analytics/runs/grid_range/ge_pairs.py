"""
Grid 1h, часть 7, финальный отчёт (бриф §2: таблицы «пара × год»): Σ P&L по паре и году (IS 2022–2025 и 2026) для узлов стенда (`out/<тег>/trades.feather`) против опоры;
итог — число пар с Σ ≥ 0 по годам и пары, где узел хуже опоры на ≥ 100 USDT за IS. Выход — markdown.
    python analytics/runs/grid_range/ge_pairs.py --ref e_3gm:0 --nodes e_3gm:6 e_3nm:16 e_3nr:4 --out out/e_7/pairs.md
"""
from __future__ import annotations

import argparse
import os
from typing import Dict, List

import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
YRS = (2022, 2023, 2024, 2025, 2026)


def table(spec: str) -> pd.DataFrame:
    tag, node = spec.split(":")
    t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
    t = t[(t["node"] == int(node)) & t["year"].isin(YRS)]
    return t.pivot_table(index="pair", columns="year", values="pnl", aggfunc="sum").reindex(columns=list(YRS)).fillna(0.0)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ref", required=True)
    ap.add_argument("--nodes", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    R = table(a.ref)
    N = {s: table(s).reindex(R.index).fillna(0.0) for s in a.nodes}
    lines: List[str] = ["# Часть 7 — «пара × год»: Σ P&L (USDT, стейк 100 × 3) опоры и узлов", "",
                        "| пара | опора 22 / 23 / 24 / 25 · 2026 | " + " | ".join(f"{s} 22 / 23 / 24 / 25 · 2026" for s in a.nodes) + " |",
                        "|---|---|" + "---|" * len(a.nodes)]
    for p in R.index:
        row = [f"{R.loc[p, y]:+.0f}" for y in YRS[:4]]
        cells = [" / ".join(row) + f" · {R.loc[p, 2026]:+.0f}"]
        for s in a.nodes:
            v = N[s].loc[p]
            cells.append(" / ".join(f"{v[y]:+.0f}" for y in YRS[:4]) + f" · {v[2026]:+.0f}")
        lines.append(f"| {p} | " + " | ".join(cells) + " |")
    lines += ["", "| узел | пар с Σ ≥ 0: 22 / 23 / 24 / 25 · 2026 | пар хуже опоры на ≥ 100 USDT за IS | пар лучше опоры на ≥ 100 USDT за IS |", "|---|---|---:|---:|"]
    for s, T in [(a.ref, R)] + list(N.items()):
        pos = " / ".join(str(int((T[y] >= 0).sum())) for y in YRS[:4]) + f" · {int((T[2026] >= 0).sum())}"
        d = T[list(YRS[:4])].sum(axis=1) - R[list(YRS[:4])].sum(axis=1)
        lines.append(f"| {s} | {pos} | {int((d <= -100).sum()) if s != a.ref else '—'} | {int((d >= 100).sum()) if s != a.ref else '—'} |")
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    open(os.path.join(BASE, a.out), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines[-6:]))
    print("PAIRS_OK")


if __name__ == "__main__":
    main()
