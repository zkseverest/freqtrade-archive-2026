"""
Часть 6 (служебное): отладка контроля sub_rnd на узлах с правилом ATR % портфеля (sub_keep_pfa) — сигналы реального узла против розыгрышей на одной паре.
    python analytics/runs/grid_range/gd_dbg_sub.py --nodes d_4b --node 8 --pair ETH --tf 2h --out-dir out/d_4b
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range import gd_stand as gs  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", required=True)
    ap.add_argument("--node", type=int, required=True)
    ap.add_argument("--pair", default="ETH")
    ap.add_argument("--tf", default="2h")
    ap.add_argument("--out-dir", required=True)
    a = ap.parse_args()
    nd = gs.norm_node(json.load(open(os.path.join(BASE, f"nodes_{a.nodes}.json")))[a.node])
    ctx = gs.build_ctx(a.pair, a.tf, [2022, 2023, 2024, 2025, 2026])
    ctx["out_dir"] = os.path.join(BASE, "out")   # файлы событий правила ATR % портфеля — out/_pfa
    ind = gs.indicators_for(ctx, nd)
    i0, s0 = gs.signals_for(ctx, nd, ind)
    lb, sb = gs.raw_signals(ctx, dict(nd, **gs.SUB_FILTER_RESET), ind)
    lr, sr_ = gs.raw_signals(ctx, nd, ind)
    print(f"реальный узел: сигналов {len(i0)}; raw без фильтров L/S {lb.sum()} / {sb.sum()}; raw узла L/S {lr.sum()} / {sr_.sum()}; pf_atr_q {nd['pf_atr_q']} keep {nd['sub_keep_pfa']}")
    for d in range(3):
        i1, s1 = gs.signals_for(ctx, dict(nd, sub_rnd=1000 + d), ind)
        print(f"розыгрыш {d}: сигналов {len(i1)}, общих с реальным {len(np.intersect1d(i0, i1))}")


if __name__ == "__main__":
    main()
