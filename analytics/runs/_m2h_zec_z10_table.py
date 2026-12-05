#!/usr/bin/env python3
"""Трек ZEC, батч z10 (шаг 4): таблица «точка × надстройка против точки без надстройки».

Читает сводки батчей (`batch_reports/<batch>_report.csv`: ячейка года = "Σ/PF/N", usdt_is, pf_min,
years_ge_gate) и сетку `zec_track/z10_grid.csv` (cfg;точка;модель;надстройка). Для каждой из 10 опорных
точек печатает строку опоры (из z8/z9) и шесть строк надстроек: Σ IS / мин PF IS / лет PF ≥ 1.15 / 2023
(Σ/PF/N) / Σ 2026, плюс дельту Σ IS и мин PF к опоре. В конце — сводка по надстройкам: у скольких точек
из 10 надстройка подняла Σ IS, мин PF, 2023.
Запуск на VPS-2 (docker): python3 /freqtrade/analytics/runs/_m2h_zec_z10_table.py
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

OVERLAYS = ("tr20", "tr25", "w2", "wa", "i35m20", "i35m15")
LABEL = {"tr20": "трейл 2.0 ATR", "tr25": "трейл 2.5 ATR", "w2": "сайзинг нед. 1.75/0.5", "wa": "сайзинг нед. 2.0/0.5",
         "i35m20": "интра 0.35/2.0", "i35m15": "интра 0.35/1.5"}


def cell(s: str) -> tuple[float, float, int]:
    """'+272/1.38/89' → (Σ, PF, N)."""
    a, b, c = str(s).split("/")
    return float(a), float(b), int(c)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--reports", default="/freqtrade/analytics/runs/m2h/batch_reports")
    ap.add_argument("--grid", default="/freqtrade/analytics/runs/m2h/zec_track/z10_grid.csv")
    ap.add_argument("--gate", type=float, default=1.15)
    a = ap.parse_args()
    rep = pd.concat([pd.read_csv(Path(a.reports) / f"{b}_report.csv") for b in ("z8", "z9", "z10")]).drop_duplicates("cfg").set_index("cfg")
    grid = pd.read_csv(a.grid, sep=";")
    points = list(dict.fromkeys(grid["точка"]))
    wins = {ov: {"Σ": 0, "minPF": 0, "2023": 0, "gate": 0} for ov in OVERLAYS}
    rows_csv = []
    print(f"{'конфиг':44s} | {'Σ IS':>7} | {'минPF':>5} | {'лет≥' + str(a.gate):>8} | {'2023 Σ/PF/N':>16} | {'2026':>6} | {'ΔΣ IS':>7} | {'ΔminPF':>6}")
    for src in points:
        r0 = rep.loc[src]
        s0, p0 = float(r0["usdt_is"]), float(r0["pf_min"])
        y23 = cell(r0["2023"]); y26 = cell(r0["2026"])
        print(f"\n{src:44s} | {s0:+7.0f} | {p0:5.2f} | {int(r0['years_ge_gate']):>8} | {y23[0]:+6.0f}/{y23[1]:.2f}/{y23[2]:<4d} | {y26[0]:+6.0f} |    опора")
        rows_csv.append({"cfg": src, "точка": src, "надстройка": "—", "Σ IS": s0, "минPF": p0, "лет≥гейт": int(r0["years_ge_gate"]),
                         "2023 Σ": y23[0], "2023 PF": y23[1], "2023 N": y23[2], "2026 Σ": y26[0], "ΔΣ IS": 0.0, "ΔминPF": 0.0})
        for _, g in grid[grid["точка"] == src].iterrows():
            cfg, ov = g["cfg"], g["надстройка"]
            if cfg not in rep.index:
                print(f"{cfg:44s} | нет сводки"); continue
            r = rep.loc[cfg]
            s, p = float(r["usdt_is"]), float(r["pf_min"])
            c23 = cell(r["2023"]); c26 = cell(r["2026"])
            print(f"  {LABEL[ov]:42s} | {s:+7.0f} | {p:5.2f} | {int(r['years_ge_gate']):>8} | {c23[0]:+6.0f}/{c23[1]:.2f}/{c23[2]:<4d} | {c26[0]:+6.0f} | {s - s0:+7.0f} | {p - p0:+6.2f}")
            wins[ov]["Σ"] += int(s > s0); wins[ov]["minPF"] += int(p > p0); wins[ov]["2023"] += int(c23[0] > y23[0])
            wins[ov]["gate"] += int(int(r["years_ge_gate"]) == 4)
            rows_csv.append({"cfg": cfg, "точка": src, "надстройка": ov, "Σ IS": s, "минPF": p, "лет≥гейт": int(r["years_ge_gate"]),
                             "2023 Σ": c23[0], "2023 PF": c23[1], "2023 N": c23[2], "2026 Σ": c26[0], "ΔΣ IS": s - s0, "ΔминPF": p - p0})
    print(f"\n=== сводка по надстройкам: у скольких точек из {len(points)} надстройка подняла Σ IS / мин PF / 2023; гейт 4/4 ===")
    for ov in OVERLAYS:
        w = wins[ov]
        print(f"{LABEL[ov]:26s}: Σ IS {w['Σ']}/{len(points)} · мин PF {w['minPF']}/{len(points)} · 2023 {w['2023']}/{len(points)} · гейт {w['gate']}")
    df = pd.DataFrame(rows_csv)
    top = df[df["надстройка"] != "—"].sort_values("минPF", ascending=False).head(8)
    print("\n=== топ-8 по мин PF IS среди надстроек ===")
    print(top[["cfg", "Σ IS", "минPF", "лет≥гейт", "2023 Σ", "2023 PF", "2026 Σ"]].to_string(index=False))
    out = Path(a.reports) / "z10_table.csv"
    df.to_csv(out, index=False)
    print("CSV:", out)


if __name__ == "__main__":
    main()
