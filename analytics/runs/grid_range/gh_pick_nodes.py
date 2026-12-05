"""
Grid 1h / 4h, часть 1, блок M4: выборка узлов-кандидатов из готового файла узлов носителя (`nodes_<тег>.json` + `_tags.json`) по спецификациям ml —
для плацебо ML, фаз 4h и freqtrade. Узел 0 исходного файла (носитель без ML) всегда первый (строка-контроль).
    python3 analytics/runs/grid_range/gh_pick_nodes.py --src h_11_4h_k6v --ml veto:mae_24:0.3 veto:mae_24:0.5 --tag h_13_4h_pl_k6v
"""
from __future__ import annotations

import argparse
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True, help="тег исходного файла узлов (nodes_<src>.json)")
    ap.add_argument("--ml", nargs="+", required=True, help="спецификации ml кандидатов")
    ap.add_argument("--tag", required=True)
    a = ap.parse_args()
    nodes = json.load(open(os.path.join(HERE, f"nodes_{a.src}.json")))
    tags = json.load(open(os.path.join(HERE, f"nodes_{a.src}_tags.json")))
    by_ml = {str(n.get("ml", "none")): i for i, n in enumerate(nodes)}
    miss = [m for m in a.ml if m not in by_ml]
    if miss:
        raise SystemExit(f"нет узлов {miss} в nodes_{a.src}.json")
    idx = [by_ml["none"]] + [by_ml[m] for m in a.ml if m != "none"]
    json.dump([nodes[i] for i in idx], open(os.path.join(HERE, f"nodes_{a.tag}.json"), "w"), ensure_ascii=False, indent=0)
    json.dump([tags[i] for i in idx], open(os.path.join(HERE, f"nodes_{a.tag}_tags.json"), "w"), ensure_ascii=False, indent=0)
    print(f"nodes_{a.tag}.json: {len(idx)} узлов ({', '.join(nodes[i].get('ml', 'none') for i in idx)})")


if __name__ == "__main__":
    main()
