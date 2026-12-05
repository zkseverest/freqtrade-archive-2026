#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs, фаза 5 — свод `pp5` (директор, 02.10.2026): для каждого объекта фазы 5
  1) hold-out: `pp5h_<cfg>` (наборы голов «отбор 2022–2024») против исходного `<cfg>` на сиде 42 — 2025 (вне отбора признаков), IS, 2026;
  2) ML поверх слоёв (К3, часть 2): доход на капитал `<cfg>` (сид 42; медиана и худший из трёх сидов — `p4/pp4s_seeds.csv` / `p3/pp3d_seeds.csv`)
     против базы без ML с теми же слоями `pp5b_<cfg>`; критерий — ML ≥ 2 × базы со слоями (на худшем сиде).
Запуск (docker VPS-2, PYTHONPATH=/freqtrade/analytics/runs): python _m2h_pairs_p5table.py [--eval p5/pp5_eval.csv]
"""
from __future__ import annotations

import argparse

import pandas as pd

from _m2h_pairs_gen import OUT

SRC = ["p3/pp3_eval.csv", "p3/pp3x_eval.csv", "p3/pp3b_eval.csv", "p3/pp3c_eval.csv", "p4/pp4b_eval.csv"]
SEEDS = ["p3/pp3d_seeds.csv", "p4/pp4s_seeds.csv"]


def yr(r: pd.Series, y: str) -> str:
    return str(r.get(y, "—"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--eval", default="p5/pp5_eval.csv")
    a = ap.parse_args()
    E = pd.read_csv(OUT / a.eval).set_index("cfg")
    U = pd.concat([pd.read_csv(OUT / f) for f in SRC if (OUT / f).exists()], ignore_index=True).drop_duplicates("cfg", keep="last").set_index("cfg")
    S = pd.concat([pd.read_csv(OUT / f) for f in SEEDS if (OUT / f).exists()], ignore_index=True).drop_duplicates("src", keep="last").set_index("src")
    objs = [c[len("pp5h_"):] for c in E.index if c.startswith("pp5h_")]
    print("=== 1. Hold-out (сид 42): исходный → hold-out | доход IS % | PF мин | 2025 Σ/PF/N | 2026 Σ/PF/N | годы 2022 | 2023 | 2024 ===")
    for c in objs:
        o, h = U.loc[c], E.loc[f"pp5h_{c}"]
        print(f"  {c}:\n     исх.  {o['ret_IS']:.2f} | {o['PF_min']:.2f} | 2025 {yr(o, '2025')} | 2026 {yr(o, '2026')} | {yr(o, '2022')} | {yr(o, '2023')} | {yr(o, '2024')}"
              f"\n     h-out {h['ret_IS']:.2f} | {h['PF_min']:.2f} | 2025 {yr(h, '2025')} | 2026 {yr(h, '2026')} | {yr(h, '2022')} | {yr(h, '2023')} | {yr(h, '2024')}")
    print("\n=== 2. ML поверх слоёв: доход на капитал ML (с42 / медиана / худший сид) против базы со слоями; отношение худший / база; PF мин; DD ст; N; 2026 ===")
    for c in objs:
        o, b = U.loc[c], E.loc[f"pp5b_{c}"]
        med = S.loc[c, "ret_IS_med"] if c in S.index else float("nan")
        worst = S.loc[c, "ret_IS_min"] if c in S.index else float("nan")
        ratio = worst / b["ret_IS"] if b["ret_IS"] > 0 else float("inf")
        print(f"  {c}: ML {o['ret_IS']:.2f} / {med:.2f} / {worst:.2f} | база со слоями {b['ret_IS']:.2f} (PF мин {b['PF_min']:.2f}, DD {b['DD_st']:.2f}, "
              f"N {b['N_yr']:.0f}, 2026 {yr(b, '2026')}, блок {b.get('block', '')}) | худший / база = "
              f"{'∞ (база ≤ 0)' if ratio == float('inf') else f'{ratio:.2f}'} | К3-2 {'✓' if ratio >= 2 else '✗'}")
        print(f"     база со слоями по годам: {yr(b, '2022')} | {yr(b, '2023')} | {yr(b, '2024')} | {yr(b, '2025')}")


if __name__ == "__main__":
    main()
