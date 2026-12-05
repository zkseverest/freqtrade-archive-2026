"""
Grid-Range, фабрика f1: сводная таблица «пара × год» (Σ USDT freqtrade) нескольких узлов из отчётов grid_report.py (раздел «Пара × год»).

    python3 analytics/runs/grid_range/pair_year_table.py --reports out/f1_K2_report.md out/f1_K3_report.md --names К2 К3 [--out ...md]
"""
from __future__ import annotations

import argparse
import re
from typing import Dict

YEARS = ["2022", "2023", "2024", "2025"]


def parse(path: str) -> Dict[str, Dict[str, str]]:
    """Пара → {год: Σ или «—», "Σ": итог}."""
    out: Dict[str, Dict[str, str]] = {}
    sec = False
    for line in open(path):
        if line.startswith("## Пара × год"):
            sec = True
            continue
        if sec and line.startswith("## "):
            break
        if not sec or not line.startswith("| ") or line.startswith("| пара") or line.startswith("|---"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        pair, ys, tot = cells[0], cells[1:5], cells[5]
        out[pair] = {y: (re.split(r"\s*/\s*", c)[0] if c not in ("", "—", "-") else "—") for y, c in zip(YEARS, ys)}
        out[pair]["Σ"] = tot
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reports", nargs="+", required=True)
    ap.add_argument("--names", nargs="+", required=True)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    data = [parse(p) for p in a.reports]
    pairs = sorted(set().union(*[d.keys() for d in data]))
    head = "| пара | " + " | ".join(f"{n} 22 / 23 / 24 / 25 · Σ" for n in a.names) + " |"
    lines = [head, "|---|" + "---|" * len(a.names)]
    for p in pairs:
        cells = []
        for d in data:
            r = d.get(p)
            cells.append("—" if r is None else " / ".join(r[y] for y in YEARS) + f" · **{r['Σ']}**")
        lines.append(f"| {p} | " + " | ".join(cells) + " |")
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
