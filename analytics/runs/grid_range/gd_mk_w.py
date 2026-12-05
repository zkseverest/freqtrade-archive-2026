"""
Grid 1h / 2h / 4h, часть 6, d·w (решение пользователя 27.10 ≈ 13:40 UTC, §7 отчёта d п. 1): узлы оси «ширина области ≥ w ATR» на 2h для оценки по четырём мерам
(контроль по Σ и по PF, 2026, просадка закр. / экв.) — К1 + ширина ≥ 3 / 3.5 / 4 / 5 / 6 (узлы 0–4), № 1 + ширина ≥ 3 / 4 / 5 / 6 (5–8), № 1 со слоями bot50 + ширина ≥ 4 (9).
    python3 analytics/runs/grid_range/gd_mk_w.py
"""
from __future__ import annotations

import json
import os
from typing import Dict, List, Tuple

BASE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    k1 = json.load(open(os.path.join(BASE, "nodes_h_1_2.json")))[0]
    n1 = dict(k1, pf_atr_q=0.4, pf_atr_w=100)
    n1b = dict(n1, max_adds=1, reentry=48, reentry_max=1, va_vp_n=70)
    items: List[Tuple[Dict, str]] = []
    for w in (3.0, 3.5, 4.0, 5.0, 6.0):
        items.append((dict(k1, mfilt=f"va_w:{w:g}:"), f"2h К1 · ширина области ≥ {w:g} ATR"))
    for w in (3.0, 4.0, 5.0, 6.0):
        items.append((dict(n1, mfilt=f"va_w:{w:g}:"), f"2h № 1 · ширина области ≥ {w:g} ATR"))
    items.append((dict(n1b, mfilt="va_w:4:"), "2h № 1 + слои bot50 (одна докупка, перезаход) · ширина области ≥ 4 ATR"))
    json.dump([n for n, _ in items], open(os.path.join(BASE, "nodes_d_w.json"), "w"), ensure_ascii=False, indent=1)
    json.dump([t for _, t in items], open(os.path.join(BASE, "nodes_d_w_tags.json"), "w"), ensure_ascii=False, indent=1)
    print(f"nodes_d_w: {len(items)} узлов")


if __name__ == "__main__":
    main()
