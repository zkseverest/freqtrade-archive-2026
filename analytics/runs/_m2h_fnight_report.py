#!/usr/bin/env python3
"""Сводка ночной фабрики по парам: база v2 (без ML) против ML-конструкций fn1 (и fn2 — гейт состояния S).
На пару: Σ IS / мин PF / лет ≥ 1.15 / 2023 / 2026 для каждой конструкции; лучшая по мин PF и лучшая по Σ.
Запуск в docker: python3 /freqtrade/analytics/runs/_m2h_fnight_report.py --batch fn1 [--batch fn2]
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import pandas as pd

ROOT = Path("/freqtrade/analytics/runs/m2h")


def cell(s: str) -> tuple[float, float, int]:
    """Ячейка «Σ/PF/N» батч-отчёта; пустая ячейка («—», год без прогона/данных) → (nan, nan, 0)."""
    parts = str(s).split("/")
    if len(parts) != 3:
        return float("nan"), float("nan"), 0
    a, b, c = parts
    return float(a), float(b), int(c)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", action="append", required=True)
    a = ap.parse_args()
    rep = pd.concat([pd.read_csv(ROOT / "batch_reports" / f"{b}_report.csv") for b in a.batch]).drop_duplicates("cfg").set_index("cfg")
    grid = pd.concat([pd.read_csv(ROOT / "fnight" / f"{b}_grid.csv", sep=";") for b in a.batch if (ROOT / "fnight" / f"{b}_grid.csv").exists()])
    bases = pd.concat([pd.read_csv(ROOT / "v2_lines/v2l1_pairs.csv"), pd.read_csv(ROOT / "v2_lines_ext/v2l2_pairs.csv")]).set_index("pair")
    rows, out_lines = [], []
    for pair, g in grid.groupby("pair", sort=False):
        b = re.search(r"Σ(\d+) PF([\d.]+)", str(bases.loc[pair, "base"])) if pair in bases.index else None
        base_s, base_pf = (int(b.group(1)), float(b.group(2))) if b else (None, None)
        out_lines.append(f"\n### {pair} — база v2: Σ {base_s} / мин PF {base_pf} (гейт базы {bases.loc[pair, 'base_gate'] if pair in bases.index else '—'})")
        for _, r in g.iterrows():
            c = r["cfg"]
            if c not in rep.index:
                out_lines.append(f"  {r['variant']:10s}: нет прогона"); continue
            q = rep.loc[c]; y23 = cell(q["2023"]); y26 = cell(q["2026"])
            rows.append({"pair": pair, "cfg": c, "variant": r["variant"], "usdt_is": float(q["usdt_is"]), "pf_min": float(q["pf_min"]),
                         "years_ge_gate": int(q["years_ge_gate"]), "y2023": y23[0], "pf2023": y23[1], "y2026": y26[0], "n_year": int(q["n_year"]),
                         "base_usdt": base_s, "base_pf": base_pf})
            out_lines.append(f"  {r['variant']:10s}: ΣIS {q['usdt_is']:+6.0f} минPF {q['pf_min']:.2f} лет≥1.15 {int(q['years_ge_gate'])} | "
                             + " | ".join(f"{y}: {q[str(y)]}" for y in (2022, 2023, 2024, 2025, 2026)))
    D = pd.DataFrame(rows)
    if D.empty:
        print("нет данных"); return
    best_pf = D.sort_values("pf_min", ascending=False).groupby("pair").head(1).set_index("pair")
    best_s = D.sort_values("usdt_is", ascending=False).groupby("pair").head(1).set_index("pair")
    print("=== по парам: база v2 → лучшая ML по мин PF · лучшая по Σ IS ===")
    print(f"{'пара':9s} | {'база Σ/PF':>12} | {'лучш. минPF: вариант Σ/минPF/2023':>40} | {'лучш. Σ: вариант Σ/минPF/2023':>38} | гейт")
    for pair in D["pair"].unique():
        p, s = best_pf.loc[pair], best_s.loc[pair]
        gate = int((D[D.pair == pair].years_ge_gate == 4).sum())
        print(f"{pair:9s} | {str(p.base_usdt):>5}/{str(p.base_pf):>5} | {p.variant:>8} {p.usdt_is:+6.0f}/{p.pf_min:.2f}/{p.y2023:+5.0f}   "
              f"| {s.variant:>8} {s.usdt_is:+6.0f}/{s.pf_min:.2f}/{s.y2023:+5.0f}   | {gate}")
    print(f"\nгейт 1.15 во всех IS-годах: {int((D.years_ge_gate == 4).sum())} конфигов у {D[D.years_ge_gate == 4].pair.nunique()} пар: "
          + ", ".join(sorted(D[D.years_ge_gate == 4].pair.unique())))
    print("\n".join(out_lines))
    D.to_csv(ROOT / "fnight" / f"{'_'.join(a.batch)}_summary.csv", index=False)


if __name__ == "__main__":
    main()
