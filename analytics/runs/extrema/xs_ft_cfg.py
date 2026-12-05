#!/usr/bin/env python3
"""Extrema_Swing x4: конфиг прогона freqtrade из шаблона ft_config.json — узел (блок `xs`), список пар, лимит позиций, плечо.
    python3 xs_ft_cfg.py <шаблон> <выход> '<строка узла>' [пары через , без /USDT:USDT] [плечо]"""
from __future__ import annotations

import json
import os
import sys


def main() -> None:
    src, dst, node = sys.argv[1], sys.argv[2], sys.argv[3]
    pairs = sys.argv[4] if len(sys.argv) > 4 else ""
    lev = float(sys.argv[5]) if len(sys.argv) > 5 and sys.argv[5] else 3.0
    c = json.load(open(src, encoding="utf-8"))
    d = dict(x.split("=", 1) for x in node.split("|"))
    c["xs"].update({"node": node, "leverage": lev})
    # цикл 5 (e6): сайзинг — блок xs.sizing из переменной окружения XS_SIZING (JSON: kind, kappa, lo, hi, q1, q2)
    if os.environ.get("XS_SIZING"):
        c["xs"]["sizing"] = json.loads(os.environ["XS_SIZING"])
    c["timeframe"] = d["tf"]
    if pairs:
        c["exchange"]["pair_whitelist"] = [f"{p}/USDT:USDT" for p in pairs.split(",")]
    lim = int(d.get("lim", 0))
    c["max_open_trades"] = lim if lim > 0 else len(c["exchange"]["pair_whitelist"])
    json.dump(c, open(dst, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"конфиг {dst}: узел {node}, плечо {lev}, пар {len(c['exchange']['pair_whitelist'])}, max_open_trades {c['max_open_trades']}")


if __name__ == "__main__":
    main()
