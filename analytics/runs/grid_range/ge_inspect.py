"""
Grid 1h, часть 7, e·0 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.1 S0): осмотр восстановленного кэша признаков ML части 1 (1h): группы колонок, метки y_*, маски m_*,
правила ref_*, популяция m_dp, даты; наборы признаков частей 1–2 и пул. Только чтение. Выход — markdown в --out.
    bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_inspect.py --out analytics/runs/grid_range/out/e_0/cache_inspect.md
"""
from __future__ import annotations

import argparse
import json
import os
from collections import Counter
from typing import List

import numpy as np
import pandas as pd

ML = "/home/dev/trade/runs/grid_1h4h/ml_ws/analytics/runs/grid_range/out/ml_h/1h"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--pairs", nargs="*", default=["BTC", "SOL", "SUI"])
    a = ap.parse_args()
    lines: List[str] = ["# e·0 — осмотр кэша ML части 1 (1h)", ""]
    for p in a.pairs:
        d = pd.read_feather(os.path.join(ML, "cache_1h", f"{p}.feather"))
        dates = pd.to_datetime(d["date"], utc=True)
        cols = list(d.columns)
        grp = Counter(c.split("__")[0] if "__" in c else (c.split("_")[0] + "_") for c in cols)
        lines.append(f"## {p}: строк {len(d)}, колонок {len(cols)}, даты {dates.iloc[0]} … {dates.iloc[-1]}")
        lines.append("группы: " + ", ".join(f"{k} {v}" for k, v in sorted(grp.items())))
        ys = [c for c in cols if c.startswith("y_")]
        ms = [c for c in cols if c.startswith("m_")]
        rs = [c for c in cols if c.startswith("ref_")]
        an = [c for c in cols if c.startswith("a_")]
        lines.append(f"метки ({len(ys)}): " + " ".join(ys))
        lines.append(f"маски ({len(ms)}): " + " ".join(f"{c}={int(d[c].astype(bool).sum())}" for c in ms))
        lines.append(f"правила ({len(rs)}): " + " ".join(rs))
        lines.append(f"якоря ({len(an)}): " + " ".join(an))
        if "m_dp" in d.columns:
            dp = d["m_dp"].astype(bool)
            lines.append(f"m_dp: {dp.mean():.3f}; первая дата m_dp {dates[dp].iloc[0] if dp.any() else '-'}")
        lines.append("")
    sets = json.load(open(os.path.join(ML, "sets_1h.json")))
    lines.append("## sets_1h.json: " + ", ".join(f"{k} ({len(v)} голов)" for k, v in sets.items()))
    p2 = os.path.join(ML, "sets_1h_p2.json")
    if os.path.exists(p2):
        s2 = json.load(open(p2))
        lines.append("## sets_1h_p2.json: " + ", ".join(f"{k}: {sorted(v)}" for k, v in s2.items()))
        for k, v in s2.items():
            for h, f in v.items():
                lines.append(f"- {k} · {h} ({len(f)}): {' '.join(f)}")
    pool = json.load(open(os.path.join(ML, "pool_features_1h.json")))
    if isinstance(pool, dict):
        lines.append("## pool_features_1h.json: " + ", ".join(f"{k} {len(v) if hasattr(v, '__len__') else v}" for k, v in pool.items()))
    else:
        lines.append(f"## pool_features_1h.json: {len(pool)} признаков")
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    open(a.out, "w").write("\n".join(lines) + "\n")
    print("\n".join(lines[:60]))
    print("INSPECT_OK")


if __name__ == "__main__":
    main()
