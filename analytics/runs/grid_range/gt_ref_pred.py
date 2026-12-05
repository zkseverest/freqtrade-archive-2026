"""
Grid TF (фабрика Grid_TF_Compare, t·2): «дамп» правил без ML для строк «как m3» — файлы <пара>.feather (date, do_predict = 1 на барах с данными,
ref_mae = ATR / close, ref_volrank = ранг ATR % за 365 д) на сетке ТФ для всех 36 пар портфеля (порог по портфелю — события всех 36 пар, как в m3).
ATR — колонка atr14 ядра для параметров узла (окна в барах — ATR14 ТФ; окна во времени — ATR(atr_n)), т. е. та же, что у стопа узла.
    python analytics/runs/grid_range/gt_ref_pred.py --tf 1h --node-json '{"atr_n": 28}' --out analytics/runs/grid_range/pred_tf/ref_1h_b [--workers 4]
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from multiprocessing import Pool
from typing import Dict, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range import grid_stand as gs  # noqa: E402

YEARS = [2022, 2023, 2024, 2025, 2026]


def one(args: Tuple[str, str, Dict, str]) -> str:
    """Файл правил пары; пары без данных / с пропусками — пропуск."""
    pair, tf, nd, out = args
    try:
        ctx = gs.build_ctx(pair, tf, YEARS)
    except (RuntimeError, FileNotFoundError) as e:
        return f"{pair}: пропуск ({str(e)[:80]})"
    ind = gs.indicators_for(ctx, gs.norm_node(nd))
    c = ctx["c_tf"]
    a = ind["atr14"].values.astype(float)
    df = pd.DataFrame({"date": ctx["dates"], "do_predict": np.where(np.isfinite(c) & np.isfinite(a), 1.0, 0.0),
                       "ref_mae": a / c, "ref_volrank": ind["vol_rank_365"].values.astype(float)})
    df.to_feather(os.path.join(out, f"{pair}.feather"))
    return f"{pair}: {len(df)} баров, do_predict {int(df['do_predict'].sum())}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tf", required=True)
    ap.add_argument("--node-json", default="{}")
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    nd = json.loads(a.node_json)
    jobs = [(p, a.tf, nd, a.out) for p in gs.PAIRS_ALL]
    with Pool(a.workers) as pool:
        for r in pool.imap(one, jobs):
            print(r, flush=True)


if __name__ == "__main__":
    main()
