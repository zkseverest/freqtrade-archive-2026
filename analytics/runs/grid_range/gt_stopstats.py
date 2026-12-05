"""
Grid TF блок 5 (бриф §2.5, `feedback_label_horizon_from_trade_stats`): горизонт метки mae_H = p80 времени до стопа (часы → бары ТФ) по стоп-сделкам
носителей ТФ (прогоны стенда t·1 — 6 носителей каждой конфигурации, 2022–2025, 10 пар); также p50 / p90 и время до дна у прибыльных сделок нет — только стопы.
    python analytics/runs/grid_range/gt_stopstats.py --runs 1h:t_1_1a 1h:t_1_1b 2h:t_1_2 4h:t_1_4a 4h:t_1_4b t_7s_1 ...
"""
from __future__ import annotations

import argparse
import math
import os

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
TFH = {"1h": 1, "2h": 2, "4h": 4}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True, help="ТФ:тег")
    a = ap.parse_args()
    print("| прогон | ТФ | стоп-сделок | p50 ч | p80 ч | p90 ч | H = p80 в барах ТФ (вверх) | доля стопов |")
    print("|---|---|---:|---:|---:|---:|---:|---:|")
    for spec in a.runs:
        tf, tag = spec.split(":")
        t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        t = t[t["year"].between(2022, 2025)]
        s = t[t["reason"] == "stop"]["dur_h"].astype(float)
        if s.empty:
            print(f"| {tag} | {tf} | 0 | — | — | — | — | 0 |")
            continue
        q = s.quantile([0.5, 0.8, 0.9]).values
        print(f"| {tag} | {tf} | {len(s)} | {q[0]:.0f} | {q[1]:.0f} | {q[2]:.0f} | {math.ceil(q[1] / TFH[tf])} | {100 * len(s) / len(t):.1f} % |")


if __name__ == "__main__":
    main()
