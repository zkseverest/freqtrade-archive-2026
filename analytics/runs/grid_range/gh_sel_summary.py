"""Сводка отбора признаков h·9 (Grid 1h / 4h, часть 1, блок M2): по ТФ и голове — размер набора P, доли групп признаков
(в том числе новых: mk__ рынок, htf__ старший ТФ, mic__ микроструктура 1h, fund__ фандинг, time__), hold-out 2025. Запуск на ВПС2 (python3 хоста)."""
import glob
import json
import os
import sys
from collections import Counter

BASE: str = sys.argv[1] if len(sys.argv) > 1 else "runs/grid_1h4h/ml_ws/analytics/runs/grid_range/out/ml_h"
NEW: tuple[str, ...] = ("mk", "htf", "mic", "fund", "time")


def group(f: str) -> str:
    """Группа признака по префиксу до «__»."""
    return f.split("__")[0] if "__" in f else "?"


def fmt(v: object) -> str:
    """Короткая запись значения hold-out."""
    if isinstance(v, float):
        return f"{v:.3f}"
    return str(v)


for tf in ("4h", "1h"):
    rows: list[str] = []
    tot: Counter = Counter()
    for p in sorted(glob.glob(os.path.join(BASE, tf, f"sel_{tf}", "*__P.json"))):
        d: dict = json.load(open(p))
        fin: list[str] = d.get("final", [])
        g: Counter = Counter(group(f) for f in fin)
        tot.update(g)
        ho: dict = d.get("holdout", {})
        hos: str = " ".join(f"{k}={fmt(v)}" for k, v in ho.items())
        new_n: int = sum(g[x] for x in NEW)
        rows.append(f"{d['head']:<9} n={len(fin):>2} new={new_n:>2} top3={','.join(fin[:3])} | {hos}")
    print(f"=== {tf}: голов {len(rows)}; группы в сумме: {dict(tot.most_common())}")
    print("\n".join(rows))
