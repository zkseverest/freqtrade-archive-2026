"""
Grid 1h / 4h, часть 1, блок M0 (бриф §2.6, `feedback_label_horizon_from_trade_stats`): таблица «носитель · сторона · сделок · стопов N / % · p25 / p50 / p80 / p90 времени
до стопа (часы и бары ТФ) · доля выходов по барьеру · hb» на 36 парах, IS 2022–2025 — основа сетки горизонтов голов MAE (H = {p50, p80 опорный, hb}).
    python analytics/runs/grid_range/gh_stopstats.py --runs "1h:F1а=h_4s1:0" "4h:F4б=h_4s4:0" ... --out out/h_6/stopstats
  run = ТФ:метка=тег:узел.
"""
from __future__ import annotations

import argparse
import json
import math
import os
from typing import List

import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
TFH = {"1h": 1, "2h": 2, "4h": 4}
YEARS = [2022, 2023, 2024, 2025]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    L: List[str] = ["# Время до стопа носителей ML (36 пар, IS 2022–2025; Grid 1h / 4h, часть 1, блок M0)", "",
                    "Бары — вверх до целого бара ТФ. Барьер — выход по времени (`time`). H-сетка голов MAE: p50, **p80 (опорный)**, hb (в барах ТФ).", "",
                    "| ТФ | носитель | сторона | сделок | стопов N / % | p25 / p50 / p80 / p90 до стопа, ч | p50 / p80 / p90, баров | у барьера % | hb, ч / баров | H-сетка mae, баров |",
                    "|---|---|---|---:|---|---|---|---:|---|---|"]
    rows = []
    for spec in a.runs:
        tfl, rest = spec.split(":", 1)
        lab, tk = rest.split("=", 1)
        tag, k = tk.split(":")
        t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        t = t[(t["node"] == int(k)) & t["year"].isin(YEARS)]
        nodes = json.load(open(os.path.join(BASE, f"nodes_{tag}.json"))) if os.path.exists(os.path.join(BASE, f"nodes_{tag}.json")) else None
        hb = int(nodes[int(k)].get("hb", 96)) if nodes else 96
        tfh = TFH[tfl]
        for side, sname in ((1, "лонг"), (-1, "шорт")):
            ts = t[t["side"] == side]
            if ts.empty:
                continue
            s = ts[ts["reason"] == "stop"]["dur_h"].astype(float)
            bar = 100 * float((ts["reason"] == "time").mean())
            if s.empty:
                L.append(f"| {tfl} | {lab} | {sname} | {len(ts)} | 0 | — | — | {bar:.1f} | {hb} / {hb // tfh} | — |")
                continue
            q = s.quantile([0.25, 0.5, 0.8, 0.9]).values
            qb = [math.ceil(x / tfh) for x in q]
            grid = sorted({qb[1], qb[2], hb // tfh})
            L.append(f"| {tfl} | {lab} | {sname} | {len(ts)} | {len(s)} / {100 * len(s) / len(ts):.1f} % | {q[0]:.0f} / {q[1]:.0f} / {q[2]:.0f} / {q[3]:.0f} | "
                     f"{qb[1]} / {qb[2]} / {qb[3]} | {bar:.1f} | {hb} / {hb // tfh} | {', '.join(str(x) for x in grid)} |")
            rows.append({"tf": tfl, "carrier": lab, "side": sname, "N": len(ts), "stops": len(s), "p25_h": q[0], "p50_h": q[1], "p80_h": q[2], "p90_h": q[3],
                         "p50_b": qb[1], "p80_b": qb[2], "p90_b": qb[3], "barrier_pct": bar, "hb_h": hb, "hb_b": hb // tfh})
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out + ".md", "w").write("\n".join(L) + "\n")
    pd.DataFrame(rows).to_csv(out + ".csv", index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
