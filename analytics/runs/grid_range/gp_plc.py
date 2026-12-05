"""
Grid 1h / 4h, часть 2: сводка плацебо «случайный бар той же доли» по CSV отчёта gp_report (узлы «<имя> — вход» и «<имя> — плацебо …, сид k»).
По годам 2022–2025: PF входа против p95 розыгрышей (лет выше p95, лет ниже p50); перцентиль USDT/год, Σ / DD, дохода на K2′; 2026 — информация.
    python analytics/runs/grid_range/gp_plc.py --csv out/p_6/plc_1h.csv --out out/p_6/plc_1h
"""
from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2022, 2023, 2024, 2025]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    R = pd.read_csv(os.path.join(BASE, a.csv))
    R["name"] = R["label"].str.replace(r"^\S+ ", "", regex=True).str.split(" — ").str[0]
    R["kind"] = np.where(R["label"].str.contains("плацебо"), "plc", "real")
    R["SDD"] = 4 * R["usd_y_36"] / R["DD_36"].replace(0, np.nan)
    L = ["# Плацебо «случайный бар той же доли» (по паре и году, среди баров состояния)", "",
         "| вход | розыгрышей | PF 22 / 23 / 24 / 25 вход | p95 случайных | лет выше p95 | лет ниже p50 | USDT/год вход / p50 / p95 (перц.) | Σ/DD (перц.) | на K2′ (перц.) | 2026 вход / p50 |",
         "|---|---:|---|---|---:|---:|---|---|---|---|"]
    for nm, g in R.groupby("name", sort=False):
        r = g[g["kind"] == "real"]
        p = g[g["kind"] == "plc"]
        if r.empty or p.empty:
            continue
        r = r.iloc[0]
        p95 = {y: float(np.nanpercentile(p[f"PF{y}_36"].replace(np.inf, np.nan), 95)) for y in YEARS}
        p50 = {y: float(np.nanpercentile(p[f"PF{y}_36"].replace(np.inf, np.nan), 50)) for y in YEARS}
        above = sum(r[f"PF{y}_36"] > p95[y] for y in YEARS)
        below = sum(r[f"PF{y}_36"] < p50[y] for y in YEARS)
        pct = lambda col: 100 * float((p[col] < r[col]).mean())  # noqa: E731
        L.append(f"| {nm} | {len(p)} | {' / '.join(f'{r[f'PF{y}_36']:.2f}' for y in YEARS)} | {' / '.join(f'{p95[y]:.2f}' for y in YEARS)} | {above} | {below} | "
                 f"{r['usd_y_36']:+.0f} / {p['usd_y_36'].median():+.0f} / {np.percentile(p['usd_y_36'], 95):+.0f} ({pct('usd_y_36'):.0f}) | "
                 f"{r['SDD']:.1f} ({pct('SDD'):.0f}) | {r['ret_K2e_36']:.1f} % ({pct('ret_K2e_36'):.0f}) | {r['S2026_36']:+.0f} / {p['S2026_36'].median():+.0f} |")
    with open(os.path.join(BASE, a.out + ".md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
