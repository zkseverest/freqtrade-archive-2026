"""
Grid-Range m3 (бриф §10.4): независимая проверка пересечения «одна пара в один час» Grid ↔ MR — попарное сравнение интервалов сделок (без часовой сетки):
часы, когда шорт Grid и лонг MR открыты одновременно на одной паре, и то же для лонга Grid. Только чтение.
    bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m3_chk_overlap.py
"""
from __future__ import annotations

import json
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_m3_common import load_ft  # noqa: E402

OUT = "/home/dev/trade/analytics/runs/grid_range/out"
MR = "/home/dev/trade/backtest_results_mr/mr"


def main() -> None:
    m3 = {r["tag"]: r for r in json.load(open(os.path.join(OUT, "m3", "merge_map.json")))}
    g, _ = load_ft(m3["m3_n01"]["zip"])
    for name, paths in (("bot41", [os.path.join(MR, "r10_m30.zip"), os.path.join(MR, "oos_r10_m30.zip")]), ("bot42", [os.path.join(MR, "aqlive_bot41.zip")])):
        m, _ = load_ft(paths)
        print(f"{name}: сторон MR {m['is_short'].value_counts().to_dict()}; Grid № 1 сторон {g['is_short'].value_counts().to_dict()}")
        res = {}
        for side in (False, True):
            gs = g[g["is_short"] == side]
            h = 0.0
            n = 0
            for p, ga in gs.groupby("pb"):
                mb = m[m["pb"] == p]
                if mb.empty:
                    continue
                for r in ga.itertuples(index=False):
                    lo = mb["open"].clip(lower=r.open)
                    hi = mb["close"].clip(upper=r.close)
                    ov = (hi - lo).dt.total_seconds().clip(lower=0) / 3600.0
                    h += float(ov.sum())
                    n += int((ov > 0).sum())
            tot = float(((gs["close"] - gs["open"]).dt.total_seconds() / 3600.0).sum())
            res["шорт" if side else "лонг"] = (h, n, tot)
        for k, (h, n, tot) in res.items():
            print(f"  Grid {k}: часов позиции {tot:.0f}, из них MR открыт на той же паре {h:.0f} ч ({100 * h / tot if tot else 0:.1f} %), пересекающихся пар сделок {n}")


if __name__ == "__main__":
    main()
