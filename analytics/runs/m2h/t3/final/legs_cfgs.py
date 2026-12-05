#!/usr/bin/env python3
"""Список уникальных конфигов из legs.json (ноги всех портфелей + REF) — через пробел в stdout.
Эшелон 3: копия `analytics/runs/m2h/t2/final/legs_cfgs.py` (15.10.2026), логика без изменений (специфики t2 в ней нет)."""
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
