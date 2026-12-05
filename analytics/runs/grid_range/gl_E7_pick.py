"""
Grid-Range M, итерация 7: выбор строк для контролей по выжимкам `out/m1_E7_<носитель>/digest.csv` (без pandas — запуск на хосте ВПС3).
Строки — ML-гейты seek:ext_O:q с гейтом M (решение пользователя: сиды 44 / 46 — только для них; плацебо — для них же, не больше --max-placebo,
приоритет: «против носителя», затем мин. PF).
Выход: nodes_m1_E7_P.json (+ _tags) — плацебо; nodes_m1_E7_S.json (+ _tags) — сиды (none + строки по носителям); печать голов для дампов сидов.

    python3 analytics/runs/grid_range/gl_E7_pick.py [--max-placebo 16]
"""
from __future__ import annotations

import argparse
import csv
import json
import os
import sys
from typing import Dict, List, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gl_nodes  # noqa: E402

A = os.path.dirname(os.path.abspath(__file__))
OUT_DIR = os.path.join(os.environ.get("R", "/home/dev/research/grid_range"), "out")     # каталог out стенда на хосте ВПС3 (в контейнере — смонтирован)
CARS = ["g", "k1", "k3", "k6", "gw", "gn"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--max-placebo", type=int, default=16)
    a = ap.parse_args()
    picked: List[Tuple[str, str, bool, float]] = []
    for c in CARS:
        p = os.path.join(OUT_DIR, f"m1_E7_{c}", "digest.csv")
        if not os.path.exists(p):
            continue
        for r in csv.DictReader(open(p)):
            if r["ml"].startswith("seek:ext_") and r["gateM"] == "True":
                picked.append((c, r["ml"], r["vs_pass"] == "True", float(r["PFmin"])))
    plc = sorted(picked, key=lambda x: (not x[2], -x[3]))[: a.max_placebo]
    nodes = [{**gl_nodes.CARRIER_NODES[c], "ml": ml} for c, ml, _, _ in plc]
    tags = [f"{c}|{ml}" for c, ml, _, _ in plc]
    json.dump(nodes, open(os.path.join(A, "nodes_m1_E7_P.json"), "w"), ensure_ascii=False, indent=0)
    json.dump(tags, open(os.path.join(A, "nodes_m1_E7_P_tags.json"), "w"), ensure_ascii=False, indent=0)
    s_nodes, s_tags = [], []
    by_car: Dict[str, List[str]] = {}
    for c, ml, _, _ in picked:
        by_car.setdefault(c, []).append(ml)
    for c, mls in by_car.items():
        for ml in ["none"] + mls:
            s_nodes.append({**gl_nodes.CARRIER_NODES[c], "ml": ml})
            s_tags.append(f"{c}|{ml}")
    json.dump(s_nodes, open(os.path.join(A, "nodes_m1_E7_S.json"), "w"), ensure_ascii=False, indent=0)
    json.dump(s_tags, open(os.path.join(A, "nodes_m1_E7_S_tags.json"), "w"), ensure_ascii=False, indent=0)
    heads = sorted({ml.split(":")[1] for _, ml, _, _ in picked}, key=lambda h: int(h.split("_")[1]))
    print(f"гейт M: {len(picked)} строк; плацебо: {len(plc)}; сиды: {len(s_nodes)} узлов; головы: {' '.join(heads)}")
    print("HEADS=" + " ".join(heads))


if __name__ == "__main__":
    main()
