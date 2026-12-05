"""
Grid 1h / 4h, часть 1 (блок 4): копия конфига freqtrade с grid.trade_from = дата начала окна (прогрев до окна, #44).
    python3 analytics/runs/grid_range/gh_cfg_from.py <src.json> <YYYY-MM-DD> <dst.json>
"""
from __future__ import annotations

import json
import sys


def main() -> None:
    src, trade_from, dst = sys.argv[1:4]
    c = json.load(open(src))
    c["grid"]["trade_from"] = trade_from
    json.dump(c, open(dst, "w"), ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
