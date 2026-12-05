#!/usr/bin/env python3
"""
ICI — аудит причинности детекторов (бриф ICI_v2_2026-10.md §2: «без заглядывания»). Для пары и стороны считает
триггеры и окна (trig, armed) всех вариантов набора на полных данных и на данных, обрезанных по бар T (df[:T]),
для нескольких T; любое расхождение на барах < T = детектор смотрит в будущее.

Запуск (ВПС2, контейнер freqtrade):
    python3 analytics/runs/ici/ici_causal_audit.py --data runs/grid_m7/data/binance/futures --pairs BTC,ZEC --set v2
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.signals import ici_core as ic  # noqa: E402
from analytics.runs.ici.ici_events import load_pair  # noqa: E402


def dets_of(df: pd.DataFrame, sgn: int, which: str) -> Dict:
    """Детекторы набора для стороны."""
    ctx = ic.build_context(df, sgn, "2h")
    return ic.all_setups(ctx) if which == "v1" else ic.all_setups_v2(ctx)


def main() -> None:
    ap = argparse.ArgumentParser(description="ICI — аудит причинности детекторов")
    ap.add_argument("--data", required=True)
    ap.add_argument("--pairs", default="BTC,ZEC")
    ap.add_argument("--set", default="v2", choices=("v1", "v2"))
    ap.add_argument("--cuts", default="0.55,0.7,0.85", help="доли длины ряда, по которые обрезаются данные")
    a = ap.parse_args()
    rep: List[Dict] = []
    for pair in a.pairs.split(","):
        df = load_pair(Path(a.data), pair, "2h")
        n = len(df)
        for sgn in (1, -1):
            full = dets_of(df, sgn, a.set)
            for c in (float(x) for x in a.cuts.split(",")):
                T = int(n * c)
                part = dets_of(df.iloc[:T], sgn, a.set)
                for name, (trig, armed) in full.items():
                    pt, pa = part[name]
                    dt = int(np.sum(trig[:T] != pt))
                    da = int(np.sum(armed[:T] != pa))
                    rep.append({"pair": pair, "sgn": sgn, "cut": c, "setup": name, "n_trig": int(trig[:T].sum()),
                                "diff_trig": dt, "diff_armed": da})
    df_r = pd.DataFrame(rep)
    bad = df_r[(df_r["diff_trig"] > 0) | (df_r["diff_armed"] > 0)]
    print(json.dumps({"checks": len(df_r), "bad": len(bad), "trig_checked": int(df_r["n_trig"].sum())}, ensure_ascii=False))
    if len(bad):
        print(bad.to_string())
    else:
        print(df_r.groupby("setup")["n_trig"].sum().to_string())


if __name__ == "__main__":
    main()
