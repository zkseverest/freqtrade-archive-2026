"""
Grid-Range M, блок А (бриф `Grid_Range_ML_2026-10.md` §3, §5 А): узлы стенда «носитель × гейт» для горизонтов и величин одиночных голов + контроль
«правило вместо модели» (ref_* / nref_* при тех же q). Порог — по портфелю pf100 (умолчание стенда).

    python3 analytics/runs/grid_range/gl_nodes_A.py --out analytics/runs/grid_range/nodes_m1_A1.json [--carriers g k1 k3 gw gn k6]
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import List, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gl_nodes  # noqa: E402

H = (5, 8, 13, 24)
Q = (0.3, 0.4, 0.5)
H_MAE = (0.5, 1.0, 1.5, 2.0)
H_HOLD = (0.0, 0.5, 1.0)
H_DG = (1.0, 1.5, 2.25)


def gates(c: str) -> List[str]:
    g = ["none", "base_dp"]
    g += [f"veto:mae_{h}:{q}" for h in H for q in Q]
    g += [f"abs:mae_{h}:{x}" for h in H for x in H_MAE]
    g += [f"veto:hold_{h}:{q}" for h in H for q in Q]
    g += [f"abs:hold_{h}:{x}" for h in H for x in H_HOLD]
    g += [f"seek:ext_{o}:{q}" for o in (6, 12) for q in Q]
    g += [f"seek:rg_{c}:{q}" for q in Q] + [f"abs:rg_{c}:0.0"]
    g += [f"veto:dg_{c}:{q}" for q in Q] + [f"abs:dg_{c}:{x}" for x in H_DG]
    for r in ("ref_mae", "ref_volrank", "ref_hold", f"ref_rg_{c}"):
        g += [f"veto:{r}:{q}" for q in Q] + [f"veto:n{r}:{q}" for q in Q]
    g += [f"seek:ref_ext_6:{q}" for q in Q] + [f"seek:nref_ext_6:{q}" for q in Q]
    return g


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--carriers", nargs="+", default=list(gl_nodes.CARRIER_NODES))
    a = ap.parse_args()
    nodes, tags = [], []
    for c in a.carriers:
        for m in gates(c):
            nodes.append({**gl_nodes.CARRIER_NODES[c], "ml": m})
            tags.append(f"{c}|{m}")
    json.dump(nodes, open(a.out, "w"), ensure_ascii=False, indent=0)
    json.dump(tags, open(a.out.replace(".json", "_tags.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(nodes)} узлов ({len(nodes) // len(a.carriers)} на носитель) → {a.out}")


if __name__ == "__main__":
    main()
