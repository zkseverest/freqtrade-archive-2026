#!/usr/bin/env python3
"""
Регрессия движка «бит-в-бит»: посделочное сравнение двух zip бэктеста freqtrade (18.09.2026, блок D §29.10).

Сравниваются пара, сторона, время входа и выхода, цены, прибыль в USDT, причина выхода. Код возврата 0 — идентичны.
ЗАПУСК: python _m2h_zip_equal.py <эталон.zip> <новый.zip>
"""
from __future__ import annotations

import json
import sys
import zipfile

KEYS = ("pair", "is_short", "open_timestamp", "close_timestamp", "open_rate", "close_rate", "profit_abs", "exit_reason")


def trades(path: str) -> list[tuple]:
    with zipfile.ZipFile(path) as z:
        name = [n for n in z.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        data = json.loads(z.read(name))
    out = []
    for strat in data["strategy"].values():
        for t in strat["trades"]:
            out.append(tuple(round(t[k], 8) if isinstance(t[k], float) else t[k] for k in KEYS))
    return sorted(out, key=lambda r: (r[2], r[0]))


def main() -> None:
    a, b = trades(sys.argv[1]), trades(sys.argv[2])
    diff = [(x, y) for x, y in zip(a, b) if x != y]
    same = len(a) == len(b) and not diff
    print(f"эталон {len(a)} сделок, новый {len(b)} сделок, Σ {sum(r[6] for r in a):+.2f} / {sum(r[6] for r in b):+.2f} → "
          f"{'ИДЕНТИЧНЫ' if same else 'РАСХОЖДЕНИЕ'}")
    for x, y in diff[:5]:
        print("  эталон:", x, "\n  новый: ", y)
    sys.exit(0 if same else 1)


if __name__ == "__main__":
    main()
