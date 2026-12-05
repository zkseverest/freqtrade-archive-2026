#!/usr/bin/env python3
"""ICI: конфиг прогона freqtrade из шаблона ft_config.json — перекрыть блок `ici` и (опционально) список пар.
    python3 ft_cfg.py <шаблон> <выход> '<json ici>' [пары через , без /USDT:USDT]"""
from __future__ import annotations

import json
import sys


def main() -> None:
    src, dst, ici, pairs = sys.argv[1], sys.argv[2], sys.argv[3], (sys.argv[4] if len(sys.argv) > 4 else "")
    c = json.load(open(src, encoding="utf-8"))
    c["ici"].update(json.loads(ici))
    if pairs:
        c["exchange"]["pair_whitelist"] = [f"{p}/USDT:USDT" for p in pairs.split(",")]
    json.dump(c, open(dst, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(f"конфиг {dst}: ici={c['ici']}, пар {len(c['exchange']['pair_whitelist'])}")


if __name__ == "__main__":
    main()
