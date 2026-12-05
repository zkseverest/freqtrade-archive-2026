#!/usr/bin/env python3
"""x0: разбор сделок стенда, которых нет среди ног P1 — проверка, что у них L = 0 (P1 отбрасывает ноги с L ≤ 0: cr = net / L)."""
from __future__ import annotations

import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.ici.ici_events import load_pair  # noqa: E402
from analytics.signals import extrema_core as xc  # noqa: E402
from analytics.signals import mr_core as mc  # noqa: E402


def main() -> None:
    data = Path(sys.argv[1])
    mm = pd.read_csv(sys.argv[2])
    mm = mm[mm["_merge"] == "right_only"]
    for _, r in mm.iterrows():
        df = load_pair(data, r["pair"], "2h")
        piv = xc.pivots(df, r["det"], mc.atr(df, 14).to_numpy(float))
        i = int((piv["conf_idx"] == int(r["c"])).to_numpy().argmax())
        p0, p1 = float(piv["price"].iloc[i]), float(piv["price"].iloc[i + 1])
        print(f"{r['pair']} c={int(r['c'])} s={int(r['s'])}: p_i={p0!r} p_i+1={p1!r} |Δ|={abs(p1 - p0)!r} → L = 0: {p0 == p1}")


if __name__ == "__main__":
    main()
