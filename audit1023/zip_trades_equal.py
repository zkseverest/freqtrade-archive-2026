#!/usr/bin/env python3
"""Регрессия движка pf2 после правки П1 / П2 (23.10.2026): все сделки двух zip — посделочно.

Сравниваются пара, сторона, время входа / выхода, цены, стейк, плечо, прибыль, причина выхода и ордера (сторона, время, цена, объём).
ЗАПУСК (VPS-2): python3 zip_trades_equal.py <эталон.zip> <новый.zip>
"""
from __future__ import annotations

import json
import sys
import zipfile

KEYS = ("pair", "is_short", "open_date", "close_date", "open_rate", "close_rate", "stake_amount", "leverage", "profit_abs", "exit_reason")


def load(zp: str) -> list[tuple]:
    with zipfile.ZipFile(zp) as z:
        fn = [n for n in z.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(z.read(fn))
    out = []
    for s in d["strategy"].values():
        for t in s["trades"]:
            orders = tuple((o.get("ft_order_side"), o.get("order_filled_timestamp"), round(o.get("safe_price", 0) or 0, 10),
                            round(o.get("amount", 0) or 0, 10)) for o in t.get("orders", []))
            out.append(tuple(round(t[k], 8) if isinstance(t[k], float) else t[k] for k in KEYS) + (orders,))
    return sorted(out, key=lambda r: (r[2], r[0]))


def main() -> None:
    a, b = load(sys.argv[1]), load(sys.argv[2])
    sa, sb = sum(r[8] for r in a), sum(r[8] for r in b)
    same = a == b
    print(f"эталон {len(a)} сделок Σ {sa:+.2f} | новый {len(b)} сделок Σ {sb:+.2f} → {'ИДЕНТИЧНЫ (бит-в-бит, с ордерами)' if same else 'РАСХОЖДЕНИЕ'}")
    if not same:
        sa_, sb_ = set(a), set(b)
        only_a = [r for r in a if r not in sb_]
        only_b = [r for r in b if r not in sa_]
        print(f"  только в эталоне {len(only_a)} (Σ {sum(r[8] for r in only_a):+.2f}), только в новом {len(only_b)} (Σ {sum(r[8] for r in only_b):+.2f})")
        for r in only_a[:15]:
            print("   эталон:", r[:10], "ордеров", len(r[10]))
        for r in only_b[:15]:
            print("   новый: ", r[:10], "ордеров", len(r[10]))
    sys.exit(0 if same else 1)


if __name__ == "__main__":
    main()
