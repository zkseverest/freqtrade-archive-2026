"""
Grid 1h / 4h, часть 1, блок P — P6: «тихие» границы деления прогона freqtrade по времени (единый прогон F1а 36 пар не помещается в 3 ГБ, а части по парам ломают общую
паузу StoplossGuard). Граница B — полночь UTC, у которой в прогоне стенда (вариант с паузой) нет открытых сделок в [B − 2 ч, B + 2 ч] и нет стопов, известных в
[B − 50 ч, B + 2 ч] (окно паузы 24 ч + блок 24 ч + запас): часть k + 1 стартует с B с пустым состоянием — те же сделки, что у единого прогона.
    python3 analytics/runs/grid_range/gh_quiet.py --trades out/h_15_ft0/trades.feather --node 2 --targets 2023-08-01 2025-03-01
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
H = pd.Timedelta(hours=1)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--trades", required=True)
    ap.add_argument("--node", type=int, required=True)
    ap.add_argument("--targets", nargs="+", required=True)
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    t = pd.read_feather(os.path.join(BASE, a.trades))
    t = t[t["node"] == a.node].copy()
    t["open"] = pd.to_datetime(t["open"], utc=True)
    t["close"] = t["open"] + pd.to_timedelta(t["dur_h"], unit="h")
    op = t["open"].to_numpy("datetime64[ns]").astype(np.int64)
    cl = (t["close"] + H).to_numpy("datetime64[ns]").astype(np.int64)        # позиция занята до конца часа выхода
    st = np.sort(cl[(t["reason"] == "stop").to_numpy()])                     # стоп известен в close + 1 ч
    res = {}
    for tg in a.targets:
        t0 = pd.Timestamp(tg, tz="UTC")
        best = None
        for dd in range(0, 90):
            for sgn in ((0,) if dd == 0 else (1, -1)):
                B = t0 + pd.Timedelta(days=sgn * dd)
                b = B.value
                lo, hi = b - 2 * H.value, b + 2 * H.value
                busy = bool(((op <= hi) & (cl >= lo)).any())
                stops = int(((st >= b - 50 * H.value) & (st <= hi)).sum())
                if not busy and stops == 0:
                    best = B
                    break
            if best is not None:
                break
        res[tg] = str(best) if best is not None else None
        print(f"цель {tg}: граница {best}")
    if a.out:
        json.dump(res, open(os.path.join(BASE, a.out), "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
