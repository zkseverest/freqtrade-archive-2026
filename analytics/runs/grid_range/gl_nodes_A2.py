"""
Grid-Range M, итерация 3 (бриф §3 сочетания, §5 В, контроль (а)): узлы стенда.
  A2_<носитель> — сочетания голов (hold + mae), (rg + mae), (ext + hold) при q-парах 0.3/0.3, 0.4/0.3, 0.3/0.4 и «правило + ML» / «правило + правило»;
  V8           — ось ранга носителя 0.8 (g8 / gw8 / k6_8) × база и лучшие гейты блока А (сравнение ML-гейта с подъёмом порога ранга);
  P1           — кандидаты блока А для плацебо ml (1000 розыгрышей; 2022–2025).

    python3 analytics/runs/grid_range/gl_nodes_A2.py --dir analytics/runs/grid_range
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import List, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gl_nodes  # noqa: E402

QP = ((0.3, 0.3), (0.4, 0.3), (0.3, 0.4))


def combos(c: str) -> List[str]:
    g = ["none", "base_dp"]
    for qa, qb in QP:
        g.append(f"veto:hold_24:{qa}+veto:mae_13:{qb}")
        g.append(f"seek:rg_{c}:{qa}+veto:mae_13:{qb}")
        g.append(f"seek:ext_12:{qa}+veto:hold_13:{qb}")
    g += ["veto:ref_mae:0.3+veto:mae_13:0.3", "veto:ref_mae:0.3+abs:mae_13:2.0", "veto:ref_volrank:0.3+veto:mae_13:0.3",
          f"veto:ref_rg_{c}:0.3+veto:mae_13:0.3", "veto:ref_mae:0.3+veto:hold_24:0.3", "veto:ref_mae:0.3+veto:ref_volrank:0.3",
          f"veto:ref_mae:0.3+veto:ref_rg_{c}:0.3"]
    return g


V8_GATES = ["none", "base_dp", "veto:mae_13:0.3", "veto:mae_24:0.3", "abs:mae_13:2.0", "abs:mae_13:1.5", "veto:ref_mae:0.3", "veto:ref_volrank:0.3",
            "veto:hold_24:0.3"]
P1: List[Tuple[str, str]] = [("k6", "veto:mae_13:0.3"), ("k6", "abs:mae_13:2.0"), ("k6", "veto:mae_24:0.4"), ("gw", "abs:mae_13:1.5"),
                             ("gn", "abs:mae_13:1.5"), ("g", "veto:hold_24:0.3"), ("k1", "seek:ext_12:0.3"), ("g", "veto:ref_mae:0.3"),
                             ("k1", "veto:ref_mae:0.4"), ("k6", "veto:ref_rg_k6:0.3"), ("k6", "veto:ref_volrank:0.3")]


def dump(path: str, pairs: List[Tuple[str, str]]) -> None:
    json.dump([{**gl_nodes.CARRIER_NODES[c], "ml": m} for c, m in pairs], open(path, "w"), ensure_ascii=False, indent=0)
    json.dump([f"{c}|{m}" for c, m in pairs], open(path.replace(".json", "_tags.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(pairs)} узлов → {path}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    a = ap.parse_args()
    for c in ("g", "k1", "k3", "gw", "gn", "k6"):
        dump(os.path.join(a.dir, f"nodes_m1_A2_{c}.json"), [(c, m) for m in combos(c)])
    dump(os.path.join(a.dir, "nodes_m1_V8.json"), [(c, m) for c in ("g8", "gw8", "k6_8") for m in V8_GATES])
    dump(os.path.join(a.dir, "nodes_m1_P1.json"), P1)


if __name__ == "__main__":
    main()
