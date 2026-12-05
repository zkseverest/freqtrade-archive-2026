"""
Часть 6 (служебное): колонки trades.feather прогона стенда и пример строки — для проектирования разборов блока B (ноги докупок).
    python analytics/runs/grid_range/gd_cols.py --run d_0b
"""
from __future__ import annotations

import argparse
import os

import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    a = ap.parse_args()
    t = pd.read_feather(os.path.join(BASE, "out", a.run, "trades.feather"))
    print(len(t), "сделок;", ", ".join(t.columns))
    print(t.iloc[0].to_dict())


if __name__ == "__main__":
    main()
