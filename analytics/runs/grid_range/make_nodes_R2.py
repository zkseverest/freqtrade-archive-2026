"""
Grid-Range R2: на принятых парах (триггер, режим, средняя) из R1 — выход при старте тренда против позиции (`regime_exit`) × стоп. Только stdlib.

    python3 make_nodes_R2.py --carriers "dev:adx:mid" "rsi2:chop:sma20" ... [--exits off brk24 cs adx ribbon bbwalk va bigbar any] [--sl atr edge] > nodes_R2.json
"""
from __future__ import annotations

import argparse
import json

BASE = {"max_adds": 0, "sl": 2.5, "hb": 96}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--carriers", nargs="+", required=True, help="носители вида триггер:режим:средняя")
    ap.add_argument("--exits", nargs="*", default=["off", "brk24", "cs", "adx", "ribbon", "bbwalk", "va", "bigbar", "any"])
    ap.add_argument("--sl", nargs="*", default=["atr"])
    ap.add_argument("--extra", default="{}", help="JSON дополнительных общих параметров")
    a = ap.parse_args()
    extra = json.loads(a.extra)
    nodes = []
    for c in a.carriers:
        trig, reg, mean = c.split(":")
        for ex in a.exits:
            for sl in a.sl:
                nd = dict(BASE)
                nd.update(extra)
                nd.update({"trigger": trig, "regime": reg, "mean_mode": mean, "regime_exit": ex, "sl_mode": sl})
                if mean == "poc":
                    nd["mid_frozen"] = 1
                nodes.append(nd)
    print(json.dumps(nodes, ensure_ascii=False, indent=0))


if __name__ == "__main__":
    main()
