"""
Grid 1h / 2h / 4h, часть 6 (бриф `agent/factory/briefs/Grid_1h4h_P6_2026-10.md` §2.1 A1 / A2, §2.2 B1): квантили колонок сделок стенда (признаки сигнального бара,
GRID_P4_COLS=1) по узлу и стороне, доля ниже порога — для порогов «квантиль сигналов шорта» (GK), «та же доля отсечённых сигналов» (ширина области) и медиан |сдвига POC|.
Окно — годы IS 2022–2025 (2026 не используется для порогов).
    python analytics/runs/grid_range/gd_q.py --run d_0a:0 --side short --col gk30 --q 0.7 0.8 0.9
    python analytics/runs/grid_range/gd_q.py --run s_1a:0 --side both --col va_w --below 5
"""
from __future__ import annotations

import argparse
import os
from typing import List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", nargs="+", required=True, help="<тег>:<узел>")
    ap.add_argument("--side", default="both", choices=["both", "long", "short"])
    ap.add_argument("--col", nargs="+", required=True)
    ap.add_argument("--q", nargs="*", type=float, default=[])
    ap.add_argument("--below", type=float, default=None, help="доля значений < порога (по колонке)")
    ap.add_argument("--abs", action="store_true", help="модуль значения (|сдвиг POC|)")
    ap.add_argument("--years", default="2022-2025")
    a = ap.parse_args()
    y0, y1 = (int(x) for x in a.years.split("-"))
    lines: List[str] = []
    for spec in a.run:
        tag, node = spec.split(":")
        t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        t = t[(t["node"] == int(node)) & (t["year"] >= y0) & (t["year"] <= y1)]
        if a.side != "both":
            t = t[t["side"] == (1 if a.side == "long" else -1)]
        for c in a.col:
            if c not in t.columns:
                lines.append(f"{spec} {a.side} {c}: нет колонки (есть: {', '.join(x for x in t.columns if x not in ('pair',))[:300]})")
                continue
            v = t[c].astype(float).values
            if a.abs:
                v = np.abs(v)
            v = v[np.isfinite(v)]
            qs = " · ".join(f"q{q:g} {np.quantile(v, q):.5g}" for q in a.q) if len(v) else "—"
            bl = f" · доля < {a.below:g}: {np.mean(v < a.below):.4f}" if a.below is not None and len(v) else ""
            lines.append(f"{spec} {a.side} {c}{' (|…|)' if a.abs else ''}: N {len(v)} (из {len(t)}) · {qs}{bl}")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
