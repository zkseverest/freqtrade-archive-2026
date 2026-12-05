"""
Grid-Range: сводка прогона стопов (носитель × стоп) по годам — указание пользователя 13.10 (стоп ближе к входу).

    python3 stops_table.py --dir out/stops_g --tags nodes_stops_tags.json [--out out/stops_g/table.md]
Ячейка года: Σ USDT / PF / N. PF ср и мин — по 2022–2025 (выборка отбора); 2026 (январь–сентябрь) — отдельно; стоп % — доля выходов по стопу за всё окно.
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    tags = json.load(open(a.tags))
    s = pd.read_csv(os.path.join(a.dir, "summary.csv"))
    s = s[s["side"] == "both"]
    years_is = [2022, 2023, 2024, 2025]
    # распределение причин выхода и частичных тейков по узлу (если есть trades.feather): граница (far) / средняя (mean) / возврат (re) / стоп / барьер
    reasons = {}
    tf = os.path.join(a.dir, "trades.feather")
    if os.path.exists(tf):
        tr = pd.read_feather(tf)
        for k, g in tr.groupby("node"):
            n = len(g)
            reasons[int(k)] = (" / ".join(f"{100 * (g['reason'] == r).mean():.0f}" for r in ("far", "mean", "re", "stop", "time")), float(g["n_takes"].mean()),
                               float(g["dur_h"].median()))
    lines = ["# Стоп ближе к входу · 36 пар · стенд (комиссия 0.06 % × 2, проскальзывание 0.02 % × 2, фандинг) · стейк 100 × плечо 3 на ногу", "",
             "Ячейка года: Σ USDT / PF / сделок. PF ср / мин — по 2022–2025; 2026 — январь–сентябрь (вне выборки отбора). Стоп % — доля сделок, закрытых по стопу; "
             "maxDD — по дневному P&L за всё окно 2022–2026.", "",
             "| узел | 2022 | 2023 | 2024 | 2025 | 2026 | Σ 22–25 | PF ср | PF мин | Σ 2026 | N | стоп % | ног | maxDD |" + (" выходы граница/средняя/возврат/стоп/барьер % | тейков/сделку | часов p50 |" if reasons else ""),
             "|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|" + ("---|---:|---:|" if reasons else "")]
    for k, tag in enumerate(tags):
        sk = s[s["node"] == k]
        cells, pfs, sums = [], [], []
        for y in years_is + [2026]:
            v = sk[sk["year"].astype(str) == str(y)]
            if v.empty or int(v["N"].iloc[0]) == 0:
                cells.append("—")
                continue
            v = v.iloc[0]
            cells.append(f"{v['sum']:+.0f} / {float(v['PF']):.2f} / {int(v['N'])}")
            if y != 2026:
                pfs.append(float(v["PF"]))
                sums.append(float(v["sum"]))
        v26 = sk[sk["year"].astype(str) == "2026"]
        s26 = float(v26["sum"].iloc[0]) if not v26.empty and int(v26["N"].iloc[0]) > 0 else float("nan")
        al = sk[sk["year"] == "all"].iloc[0]
        extra = ""
        if reasons:
            rs, tk, hh = reasons.get(k, ("—", float("nan"), float("nan")))
            extra = f" {rs} | {tk:.2f} | {hh:.0f} |"
        lines.append(f"| {tag} | " + " | ".join(cells) + f" | {sum(sums):+.0f} | {np.mean(pfs):.2f} | {np.min(pfs):.2f} | {s26:+.0f} | {int(al['N'])} | "
                     f"{float(al['stop_share']):.0f} | {float(al['legs']):.2f} | {float(al['maxDD']):.0f} |" + extra)
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
