"""
Grid 1h, часть 7, блок G (бриф §2.3): узлы гейтов ML по сторонам на опоре (F1а-фин `nodes_e_0a:0` / GW8-фин `:1`): для каждой головы — общий порог vetoB q {0.2, 0.3, 0.4},
раздельные пороги vetoL + vetoS (q 0.3 / 0.3), вето только лонга / только шорта (q 0.3); порог — нижние q последних 100 событий портфеля (стороны). Первый узел — опора без ML.
    python3 analytics/runs/grid_range/ge_mk_g.py --tag e_3g --base 0 --heads contx mae200_p80 … [--q 0.2 0.3 0.4] [--extra "vetoL:contx:0.2+vetoS:contx:0.4"]
"""
from __future__ import annotations

import argparse
import json
import os

BASE = os.path.dirname(os.path.abspath(__file__))
NAMES = {0: "F1а-фин", 1: "GW8-фин"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--base", type=int, default=0)
    ap.add_argument("--heads", nargs="+", required=True)
    ap.add_argument("--q", type=float, nargs="+", default=[0.2, 0.3, 0.4])
    ap.add_argument("--sides", default="sep,L,S", help="варианты сторон при q 0.3: sep (раздельные), L, S")
    ap.add_argument("--extra", nargs="*", default=[], help="дополнительные спецификации ml как есть")
    a = ap.parse_args()
    base = json.load(open(os.path.join(BASE, "nodes_e_0a.json")))[a.base]
    nm = NAMES.get(a.base, f"опора {a.base}")
    nodes, tags = [dict(base)], [f"{nm} — опора без ML"]
    for h in a.heads:
        for q in a.q:
            nodes.append(dict(base, ml=f"vetoB:{h}:{q:g}"))
            tags.append(f"{nm} + вето {h} нижние {int(round(100 * q))} % (общий порог, обе стороны)")
        for v in [x for x in a.sides.split(",") if x]:
            if v == "sep":
                nodes.append(dict(base, ml=f"vetoL:{h}:0.3+vetoS:{h}:0.3"))
                tags.append(f"{nm} + вето {h} 30 % — раздельные пороги лонг / шорт")
            elif v == "L":
                nodes.append(dict(base, ml=f"vetoL:{h}:0.3"))
                tags.append(f"{nm} + вето {h} 30 % — только лонг")
            elif v == "S":
                nodes.append(dict(base, ml=f"vetoS:{h}:0.3"))
                tags.append(f"{nm} + вето {h} 30 % — только шорт")
    for sp in a.extra:
        nodes.append(dict(base, ml=sp))
        tags.append(f"{nm} + {sp}")
    json.dump(nodes, open(os.path.join(BASE, f"nodes_{a.tag}.json"), "w"), ensure_ascii=False, indent=1)
    json.dump(tags, open(os.path.join(BASE, f"nodes_{a.tag}_tags.json"), "w"), ensure_ascii=False, indent=1)
    print(f"{a.tag}: узлов {len(nodes)}")


if __name__ == "__main__":
    main()
