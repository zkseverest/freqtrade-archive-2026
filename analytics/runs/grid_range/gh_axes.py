"""
Grid 1h / 4h, часть 1 (фабрика Grid_1h4h_P1, блок 2 / 3): файл узлов «опорный узел + варианты по одной оси» (редкая сетка, `feedback_sparse_grids`).
Узел 0 — опорный (без изменений), далее по одному узлу на каждое значение оси (одна ось за раз) или на сочетание (--combo).
    python3 analytics/runs/grid_range/gh_axes.py --src h_0r1 --idx 0 --name F1а --tag h_2_1 \
        --axis vol_min=0.65,0.9 --axis step*max_adds=0.5*2,0.5*3,0.75*2,1.0*2,1.0*3 --axis sl=2.5,5.0 --axis vp_n=75,150 --axis hb=48,168
    --combo "vol_min=0.9;sl=5.0" — узел с несколькими правками сразу (через ;).
"""
from __future__ import annotations

import argparse
import copy
import json
import os
from typing import Any, Dict, List, Tuple

HERE = os.path.dirname(os.path.abspath(__file__))


def num(x: str) -> Any:
    try:
        f = float(x)
        return int(f) if f.is_integer() and "." not in x else f
    except ValueError:
        return x


def edits_of_axis(spec: str) -> List[List[Tuple[str, Any]]]:
    """«k=v1,v2» или «k1*k2=a*b,c*d» → список наборов правок."""
    keys, vals = spec.split("=", 1)
    ks = keys.split("*")
    out = []
    for v in vals.split(","):
        vs = v.split("*")
        assert len(vs) == len(ks), spec
        out.append([(k, num(x)) for k, x in zip(ks, vs)])
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--idx", type=int, required=True)
    ap.add_argument("--name", required=True, help="короткое имя опорного узла для меток (F1а / F4б)")
    ap.add_argument("--tag", required=True)
    ap.add_argument("--axis", action="append", default=[])
    ap.add_argument("--combo", action="append", default=[])
    ap.add_argument("--no-ref", action="store_true", help="без опорного узла 0")
    a = ap.parse_args()
    base = json.load(open(os.path.join(HERE, f"nodes_{a.src}.json")))[a.idx]
    btag = json.load(open(os.path.join(HERE, f"nodes_{a.src}_tags.json")))[a.idx]
    pref = btag.split(" — ")[0].split(" [")[0].replace(a.name + " ", "")   # «1h-a:K6_8»
    nodes: List[Dict] = [] if a.no_ref else [copy.deepcopy(base)]
    tags: List[str] = [] if a.no_ref else [f"{a.name} {pref} [опорный]"]
    sets = [e for s in a.axis for e in edits_of_axis(s)]
    sets += [[(k, num(v)) for k, v in (kv.split("=", 1) for kv in c.split(";"))] for c in a.combo]
    for ed in sets:
        nd = copy.deepcopy(base)
        for k, v in ed:
            nd[k] = v
        if nd == base:
            continue
        nodes.append(nd)
        tags.append(f"{a.name} {pref} [" + "; ".join(f"{k}={v}" for k, v in ed) + "]")
    json.dump(nodes, open(os.path.join(HERE, f"nodes_{a.tag}.json"), "w"), ensure_ascii=False, indent=0)
    json.dump(tags, open(os.path.join(HERE, f"nodes_{a.tag}_tags.json"), "w"), ensure_ascii=False, indent=0)
    for k, t in enumerate(tags):
        print(f"  {k}: {t}")


if __name__ == "__main__":
    main()
