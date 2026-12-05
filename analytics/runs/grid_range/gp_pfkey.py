"""
Grid 1h / 4h, часть 2, блок F: ключ файла событий порога по портфелю стенда (`grid_stand.pf_key`) для узла и дампа — путь `out/_pf/<ключ>.feather` для движка
`GridRangePredFile` (grid.ml_pf_events). Печатает ключ, путь и наличие файла.
    python analytics/runs/grid_range/gp_pfkey.py --nodes p_10p_1h --node 0 --pred-dir analytics/runs/grid_range/pred_h/gp_1h_s42
"""
from __future__ import annotations

import argparse
import json
import os
import sys

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range import grid_stand as gs  # noqa: E402   (на ВПС2 grid_stand.py = копия grid_stand_tf.py)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", required=True)
    ap.add_argument("--node", type=int, default=0)
    ap.add_argument("--pred-dir", required=True)
    a = ap.parse_args()
    nd = gs.norm_node(json.load(open(os.path.join(os.path.dirname(gs.__file__), f"nodes_{a.nodes}.json")))[a.node])
    gs.PRED_DIRS = [a.pred_dir]
    key = gs.pf_key(nd)
    path = gs.pf_events_path(gs.OUT_DIR, key)
    print(f"PFKEY {key} {path} {'есть' if os.path.exists(path) else 'НЕТ'}")


if __name__ == "__main__":
    main()
