"""
Grid-Range M, итерации 10–11 (решение пользователя 14.10): узлы стенда.

  e10 — плацебо по Σ / DD и мин. PF для отсева по экстремуму: g / k1 / k3 × seek ext_3 / ext_12 × q 0.3 / 0.4 (сид 42) и правило «позиция close в окне»
        той же доли: seek:nref_ext_O:q везде + seek:ref_ext_O:q там, где прямой знак лучше по Σ / DD (k1 / k3, O = 3; итерация 7);
  v11 — срезы ранга ATR % за 365 д (vol_min / vol_max стенда, без ML) на G (с пин-баром), GW (без пин-бара, обе стороны), К6-каркасе (GW, только лонг):
        срезы [0, 0.2), [0.2, 0.4), [0.4, 0.5), [0.5, 0.65), [0.65, 0.8), [0.8, 1.0] и полосы [0.3, 0.8], [0.4, 0.9], [0.5, 0.9], [0.65, 0.95], [0.3, 0.7] + опорные узлы;
  v11a — те же срезы по ATR % в процентах цены: квантили по пулу недавних сигналов портфеля (pf100; veto:ref_mae:a + veto:nref_mae:1−b) на каркасах без фильтра ранга.

    python3 analytics/runs/grid_range/gl_nodes_V11.py e10|v11|v11a --out <nodes.json>
Выход: <nodes.json> и <nodes>_tags.json («носитель|метка»).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gl_nodes  # noqa: E402

CN = gl_nodes.CARRIER_NODES
SLICES: List[Tuple[float, float]] = [(0.0, 0.2), (0.2, 0.4), (0.4, 0.5), (0.5, 0.65), (0.65, 0.8), (0.8, 1.0)]
BANDS: List[Tuple[float, float]] = [(0.3, 0.8), (0.4, 0.9), (0.5, 0.9), (0.65, 0.95), (0.3, 0.7)]
FRAMES: Dict[str, Dict] = {"G": {**CN["g"]}, "GW": {**CN["gw"]}, "K6": {**CN["gw"], "sides": "long"}}   # каркас К6 = GW только лонг
BASE_OF: Dict[str, str] = {"G": "g", "GW": "gw", "K6": "k6"}


def e10() -> Tuple[List[Dict], List[str]]:
    nodes, tags = [], []
    for c in ("g", "k1", "k3"):
        for ml in ["none"] + [f"seek:ext_{o}:{q}" for o in (3, 12) for q in (0.3, 0.4)] + [f"seek:nref_ext_{o}:{q}" for o in (3, 12) for q in (0.3, 0.4)] \
                + ([f"seek:ref_ext_3:{q}" for q in (0.3, 0.4)] if c in ("k1", "k3") else []):
            nodes.append({**CN[c], "ml": ml})
            tags.append(f"{c}|{ml}")
    return nodes, tags


def v11() -> Tuple[List[Dict], List[str]]:
    nodes, tags = [], []
    for fr, base in FRAMES.items():
        nodes.append({**CN[BASE_OF[fr]], "ml": "none"})
        tags.append(f"{fr}|none")                                   # опорный узел носителя (G / GW ранг ≥ 0.5, К6 ≥ 0.65)
        for kind, lst in (("срез", SLICES), ("полоса", BANDS)):
            for a, b in lst:
                # vol_min / vol_max = 0 — фильтр выключен; верх 1.0 = без верхней границы
                nodes.append({**base, "vol_min": a, "vol_max": (0.0 if b >= 1.0 else b), "ml": "none"})
                tags.append(f"{fr}|rank:{kind}:{a}-{b}")
    return nodes, tags


def v11a() -> Tuple[List[Dict], List[str]]:
    nodes, tags = [], []
    for fr, base in FRAMES.items():
        b0 = {**base, "vol_min": 0.0, "vol_max": 0.0}
        nodes.append({**b0, "ml": "none"})
        tags.append(f"{fr}|none")                                   # каркас без фильтра ранга (опора срезов ATR %)
        nodes.append({**b0, "ml": "base_dp"})
        tags.append(f"{fr}|base_dp")
        for kind, lst in (("срез", SLICES), ("полоса", BANDS)):
            for a, b in lst:
                atoms = ([f"veto:ref_mae:{a}"] if a > 0 else []) + ([f"veto:nref_mae:{round(1.0 - b, 2)}"] if b < 1.0 else [])
                nodes.append({**b0, "ml": "+".join(atoms)})
                tags.append(f"{fr}|atr:{kind}:{a}-{b}")
    return nodes, tags


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("what", choices=["e10", "v11", "v11a"])
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    nodes, tags = {"e10": e10, "v11": v11, "v11a": v11a}[a.what]()
    json.dump(nodes, open(a.out, "w"), ensure_ascii=False, indent=0)
    json.dump(tags, open(a.out.replace(".json", "_tags.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(nodes)} узлов → {a.out}")


if __name__ == "__main__":
    main()
