"""
Grid-Range R3: на финалистах R2 (триггер:режим:средняя:выход:стоп) — издержки (`atr_pct_min`), барьер, докупки, сторона. Только stdlib.

    python3 make_nodes_R3.py --carriers "rsi7:va:sma20:any:atr" ... > nodes_R3.json
Оси (по одной поверх носителя): atr_pct_min {0.6, 0.8, 1.0}, hb {48, 168}, max_adds {1 (step 1 ATR, тейк prev), 1 + hold}, sides long, ts 1,
base_tp 0.5, mid_frozen 1, vol_min 0.5 — плюс носитель как есть (контроль).
"""
from __future__ import annotations

import argparse
import json

BASE = {"max_adds": 0, "sl": 2.5, "hb": 96}
AXES = [{}, {"atr_pct_min": 0.6}, {"atr_pct_min": 0.8}, {"atr_pct_min": 1.0}, {"hb": 48}, {"hb": 168},
        {"max_adds": 1}, {"max_adds": 1, "aux_exit": "hold"}, {"sides": "long"}, {"ts": 1}, {"base_tp": 0.5}, {"mid_frozen": 1}, {"vol_min": 0.5}]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--carriers", nargs="+", required=True, help="носители вида триггер:режим:средняя:выход:стоп")
    a = ap.parse_args()
    nodes = []
    for c in a.carriers:
        trig, reg, mean, ex, sl = c.split(":")
        for ax in AXES:
            nd = dict(BASE)
            nd.update({"trigger": trig, "regime": reg, "mean_mode": mean, "regime_exit": ex, "sl_mode": sl})
            if mean == "poc":
                nd["mid_frozen"] = 1
            nd.update(ax)
            nodes.append(nd)
    print(json.dumps(nodes, ensure_ascii=False, indent=0))


if __name__ == "__main__":
    main()
