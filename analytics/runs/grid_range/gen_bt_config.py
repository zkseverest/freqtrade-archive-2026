"""
Grid-Range: конфиг бэктеста freqtrade из базового шаблона + переопределения секции `grid`. Только stdlib (на хостах ВПС3/ВПС2 нет pandas).

    python3 gen_bt_config.py --grid '{"d0":1.0,"step":1.0,"max_adds":3}' [--pairs BTC ETH] [--tf 2h] [--trade-from 2022-01-01] --out runs/bt/base.json
"""
from __future__ import annotations

import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    """Собрать конфиг: шаблон → timeframe → секция grid (JSON поверх шаблона) → пары → trade_from."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--grid", default=None, help="JSON с переопределениями секции grid")
    ap.add_argument("--tf", default="2h")
    ap.add_argument("--pairs", nargs="*", default=None)
    ap.add_argument("--trade-from", default=None)
    ap.add_argument("--max-open-trades", type=int, default=None)
    ap.add_argument("--base", default=os.path.join(HERE, "grid_base_config.json"))
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    cfg = json.load(open(a.base))
    cfg["timeframe"] = a.tf
    g = dict(cfg["grid"])
    if a.grid:
        g.update(json.loads(a.grid))
    if a.trade_from:
        g["trade_from"] = a.trade_from
    cfg["grid"] = g
    if a.pairs:
        cfg["exchange"]["pair_whitelist"] = [f"{p}/USDT:USDT" for p in a.pairs]
        cfg["max_open_trades"] = len(a.pairs)
    if a.max_open_trades is not None:
        cfg["max_open_trades"] = a.max_open_trades
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    json.dump(cfg, open(a.out, "w"), ensure_ascii=False, indent=1)
    print(a.out, json.dumps(g, ensure_ascii=False))


if __name__ == "__main__":
    main()
