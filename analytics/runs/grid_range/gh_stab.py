"""
Grid 1h / 4h, часть 1 (фабрика Grid_1h4h_P1, блок 3, бриф §2.3): по финалистам на 36 парах —
(1) стабильность знака: пара в плюсе в ≥ 3 годах из 4 (полные пары; молодые — все годы с данными) — по подмножествам 10 / 26 / 36;
(2) персистентность рангов пар: ρ Спирмена Σ пары 2022–23 против Σ 2024–25 (только полные пары — с данными все 4 года), по подмножествам;
(3) доля пар-лет в плюсе и минимальный год пары.
    python analytics/runs/grid_range/gh_stab.py --nodes "F1а=h_0r1:0" "F4б=h_0r4:1" --out out/h_4/stab
"""
from __future__ import annotations

import argparse
import os
from typing import Dict, List

import numpy as np
import pandas as pd

from analytics.runs.grid_range.gh_report import FIRST_YEAR, P10, P26, SUBSETS, YEARS, active_years

BASE = "/home/dev/trade/analytics/runs/grid_range"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", nargs="+", required=True, help="метка=тег:узел")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    L: List[str] = ["# Стабильность пар и персистентность рангов (Grid 1h / 4h, часть 1, блок 3)", "",
                    "Полные пары — с данными все 4 года IS (31 из 36: без ARPA, OP, SUI, TAO, POL). ρ — Спирмен Σ пары 2022–23 против Σ 2024–25 (полные пары).", "",
                    "| узел | пары | пар в плюсе ≥ 3 из 4 (полные) | молодые в плюсе все годы | пар-лет в плюсе | ρ 22–23 → 24–25 | пары в минусе по сумме IS |",
                    "|---|---|---|---|---|---:|---|"]
    rows: List[Dict] = []
    for spec in a.nodes:
        lab, rest = spec.split("=", 1)
        tag, k = rest.split(":")
        t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        t = t[(t["node"] == int(k)) & t["year"].isin(YEARS)]
        for sname, pairs in SUBSETS.items():
            full_ok = full_n = young_ok = young_n = py_pos = py_n = 0
            a_, b_, neg = [], [], []
            for p in pairs:
                tp = t[t["pair"] == p]
                ay = active_years(p)
                sy = {y: float(tp[tp["year"] == y]["pnl"].sum()) for y in YEARS}
                pos = sum(sy[y] > 0 for y in ay)
                py_pos += pos
                py_n += len(ay)
                if sum(sy[y] for y in ay) < 0:
                    neg.append(p)
                if len(ay) == 4:
                    full_n += 1
                    full_ok += int(pos >= 3)
                    a_.append(sy[2022] + sy[2023])
                    b_.append(sy[2024] + sy[2025])
                else:
                    young_n += 1
                    young_ok += int(pos == len(ay))
            rho = float(pd.Series(a_).rank().corr(pd.Series(b_).rank())) if len(a_) >= 5 else float("nan")
            L.append(f"| {lab} | {sname} | {full_ok} / {full_n} | {young_ok} / {young_n} | {py_pos} / {py_n} | {rho:+.2f} | {' '.join(neg) if neg else '—'} |")
            rows.append({"node": lab, "subset": sname, "full_ok": full_ok, "full_n": full_n, "young_ok": young_ok, "young_n": young_n,
                         "py_pos": py_pos, "py_n": py_n, "rho": rho, "neg": " ".join(neg)})
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out + ".md", "w").write("\n".join(L) + "\n")
    pd.DataFrame(rows).to_csv(out + ".csv", index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
