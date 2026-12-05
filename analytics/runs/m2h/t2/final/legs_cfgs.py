#!/usr/bin/env python3
"""Список уникальных конфигов из legs.json (ноги всех портфелей + REF) — через пробел в stdout."""
import json
import sys

L = json.load(open(sys.argv[1]))
s: set[str] = set()
for k, v in L.items():
    if k == "REF":
        s |= set(v.values())
    else:
        s |= {x[0] for x in v["legs"].values()}
print(" ".join(sorted(s)))
