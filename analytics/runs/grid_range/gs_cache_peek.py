"""
Grid 1h / 4h, часть 4, блок T: состав кэша признаков Feature Lab части 1 (runs/grid_1h4h/ml_ws/.../out/ml_h/<ТФ>/cache_<ТФ>/<пара>.feather) — колонки по группам, диапазон дат,
пул признаков (pool_features_<ТФ>.json). Лёгкий просмотр одной пары.
    bash runs/grid_1h4h_p4/run_py.sh analytics/runs/grid_range/gs_cache_peek.py 1h ETH
"""
from __future__ import annotations

import collections
import json
import os
import sys

import pandas as pd

ML = "/home/dev/trade/runs/grid_1h4h/ml_ws/analytics/runs/grid_range/out/ml_h"


def main() -> None:
    tf, pair = sys.argv[1], sys.argv[2]
    d = os.path.join(ML, tf)
    print("файлы:", sorted(os.listdir(d))[:20])
    t = pd.read_feather(os.path.join(d, f"cache_{tf}", f"{pair}.feather"))
    print("строк", len(t), "колонок", len(t.columns))
    if "date" in t.columns:
        print("даты", t["date"].min(), "→", t["date"].max())
    grp = collections.Counter(c.split("__")[0] if "__" in c else c.split("_")[0] for c in t.columns)
    print("группы:", dict(grp.most_common(40)))
    print("первые колонки:", list(t.columns[:12]))
    pf = os.path.join(d, f"pool_features_{tf}.json")
    if os.path.exists(pf):
        pool = json.load(open(pf))
        pool = pool if isinstance(pool, list) else pool.get("features", pool)
        print("пул признаков:", len(pool), list(pool)[:10])
    print("готово за 0 с")


if __name__ == "__main__":
    main()
