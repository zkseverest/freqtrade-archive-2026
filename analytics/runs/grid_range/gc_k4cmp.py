"""
Grid 1h / 4h, часть 5, блок K4 (бриф §2.1): сверка freqtrade ↔ стенд по агрегатам — сделки freqtrade-zip (`gp_concur.load_series`, окно 2022-01-01 → 2026-10-13, 36 пар) против цепочки
`gc_pf.py` (out/c_13s/pf.csv: slip 0, приоритет «порядок белого списка» как freqtrade, модель ликвидаций stand): N/год, USDT/год IS, ликвидации (freqtrade — exit_reason с «liquidation»),
PF по годам, 2026 Σ. Правило брифа: N ±3 %, Σ ±5 %, ликвидации 1 : 1.
    bash runs/grid_1h4h_p5/run_py.sh analytics/runs/grid_range/gc_k4cmp.py --zips zip:K4a=backtest_results/grid_1h4h_p5/gc_K4a.zip … --chains out/c_13s/pf.csv --out out/c_13/recon
"""
from __future__ import annotations

import argparse
import os
import sys
from typing import List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range.gp_concur import load_series  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = (2022, 2023, 2024, 2025)


def pf(x: np.ndarray) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else float("inf")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zips", nargs="+", required=True, help="zip:<цепочка>=<путь>")
    ap.add_argument("--chains", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    C = pd.read_csv(os.path.join(BASE, a.chains)).set_index("name")
    L: List[str] = ["# K4 — сверка freqtrade ↔ стенд (агрегаты)", "",
                    "| цепочка | N/год ft / ст | ΔN | USDT/год ft / ст | ΔΣ | ликв. IS ft / ст | PF 22 / 23 / 24 / 25 ft | PF ст | 2026 ft / ст | вердикт |",
                    "|---|---|---:|---|---:|---|---|---|---|---|"]
    for spec in a.zips:
        lab, path = spec[4:].split("=", 1)
        _, t = load_series(f"x=zip:{path}")
        ti = t[t["year"].isin(YEARS)]
        n_y, usd = len(ti) / 4, float(ti["pnl"].sum()) / 4
        liq = int(ti["reason"].astype(str).str.contains("liquidation").sum())
        s26 = float(t.loc[t["year"] == 2026, "pnl"].sum())
        if lab not in C.index:
            L.append(f"| {lab} | {n_y:.0f} / — | | {usd:+.0f} / — | | {liq} / — | | | {s26:+.0f} / — | нет цепочки |")
            continue
        c = C.loc[lab]
        dn = 100 * (n_y / c["N_y"] - 1)
        ds = 100 * (usd / c["usd_y"] - 1)
        ok = abs(dn) <= 3 and abs(ds) <= 5 and liq == int(c["liq_N"])
        L.append(f"| {lab} | {n_y:.0f} / {c['N_y']:.0f} | {dn:+.1f} % | {usd:+.0f} / {c['usd_y']:+.0f} | {ds:+.1f} % | {liq} / {int(c['liq_N'])} | "
                 + " / ".join(f"{pf(ti.loc[ti['year'] == y, 'pnl'].values):.2f}" for y in YEARS)
                 + f" | {' / '.join(f'{c[f'PF{y}']:.2f}' for y in YEARS)} | {s26:+.0f} / {c['S2026']:+.0f} | {'✓' if ok else '✗'} |")
    od = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(od), exist_ok=True)
    open(od + ".md", "w").write("\n".join(L) + "\n")
    print("\n".join(L), flush=True)


if __name__ == "__main__":
    main()
