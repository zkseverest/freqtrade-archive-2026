"""
Grid-Range m5 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §13): узлы стенда и freqtrade программы m5. Только stdlib (хост ВПС3).

    python3 gl_m5_nodes.py s --out <nodes.json>        # §13.2 блок S: опора, S-stop (сглаживание × x), S-exit (сглаживание × x), контроль regime_exit va
    python3 gl_m5_nodes.py r --out <nodes.json>        # §13.3 блок R: опора, перезаход W {24, 48} × сглаживание × не более {1, 2}
    python3 gl_m5_nodes.py n --out <nodes.json>        # §13.1 блок N на стенде (модель ликвидации): опора со стопом, N1 / N2 × плечо {3, 5}
    python3 gl_m5_nodes.py b --out <nodes.json>        # §13.4 блок B: носители без ML и без пин-бара (К6, К6_8, GW8 = GN8) + справочно К1 / К3
    python3 gl_m5_nodes.py ftgrid --carrier k6 [--gx '{...}']   # секция grid freqtrade для носителя без ML (класс GridRangePredFile)
Узлы ступени 1 — № 6, № 7, № 9 (ML-дампы m2_top15 как есть) и носители без ML К6, К6_8, GW8; ступень 2 — № 8, № 10 (--stage 2).
Метки — в <nodes>_tags.json: «база|вариант».
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List, Tuple

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_m2_nodes import TOP15  # noqa: E402
from gl_nodes import CARRIER_NODES  # noqa: E402

SMOOTH = [("off", 0), ("ema6", 0), ("med12", 0), ("hyst0.5", 0), ("off", 70)]        # (va_smooth, va_vp_n): 4 сглаживания + «длинное окно» vp_n 70


def bases(stage: int) -> List[Tuple[str, Dict]]:
    """Опорные узлы: ML-победители без пин-бара и их носители без ML."""
    nums = [6, 7, 9] if stage == 1 else [8, 10]
    out = []
    for n in nums:
        t = next(x for x in TOP15 if x[0] == n)
        out.append((f"n{n:02d}", {**CARRIER_NODES[t[1]], "ml": t[2]}))
    if stage == 1:
        for c in ("k6", "k6_8", "gw8"):
            out.append((c, {**CARRIER_NODES[c], "ml": "none"}))
    return out


def sm_tag(sm: str, vpn: int) -> str:
    return "vp70" if vpn else sm


def mode_s(stage: int) -> Tuple[List[Dict], List[str]]:
    nodes, tags = [], []
    for name, b in bases(stage):
        nodes.append(dict(b))
        tags.append(f"{name}|base")
        nodes.append({**b, "regime_exit": "va"})
        tags.append(f"{name}|raw_va_exit")
        for sm, vpn in SMOOTH:
            for x in (0.5, 1.0, 2.0):
                nodes.append({**b, "sl_mode": "va", "sl": x, "va_smooth": sm, "va_vp_n": vpn})
                tags.append(f"{name}|sstop_{sm_tag(sm, vpn)}_x{x:g}")
            for x in (0.0, 0.5):
                nodes.append({**b, "va_exit": x, "va_smooth": sm, "va_vp_n": vpn})
                tags.append(f"{name}|sexit_{sm_tag(sm, vpn)}_x{x:g}")
    return nodes, tags


def mode_r(stage: int) -> Tuple[List[Dict], List[str]]:
    nodes, tags = [], []
    for name, b in bases(stage):
        nodes.append(dict(b))
        tags.append(f"{name}|base")
        for sm, vpn in SMOOTH:
            for w in (24, 48):
                for rmax in (1, 2):
                    nodes.append({**b, "reentry": w, "reentry_max": rmax, "va_smooth": sm, "va_vp_n": vpn})
                    tags.append(f"{name}|re_{sm_tag(sm, vpn)}_w{w}_m{rmax}")
    return nodes, tags


def mode_n(stage: int) -> Tuple[List[Dict], List[str]]:
    nodes, tags = [], []
    for name, b in bases(stage):
        for lev in (3, 5):
            nodes.append({**b, "lev": lev, "liq": 1})
            tags.append(f"{name}|stop_L{lev}")
            nodes.append({**b, "lev": lev, "liq": 1, "sl_mode": "off"})
            tags.append(f"{name}|N1_L{lev}")
            nodes.append({**b, "lev": lev, "liq": 1, "sl_mode": "off", "hb": 0})
            tags.append(f"{name}|N2_L{lev}")
    return nodes, tags


def mode_b() -> Tuple[List[Dict], List[str]]:
    nodes, tags = [], []
    for c in ("k6", "k6_8", "gw8", "k1", "k3"):
        nodes.append({**CARRIER_NODES[c], "ml": "none"})
        tags.append(f"{c}|base")
    return nodes, tags


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["s", "r", "n", "b", "ftgrid"])
    ap.add_argument("--out", default=None)
    ap.add_argument("--stage", type=int, default=1)
    ap.add_argument("--carrier", default="k6")
    ap.add_argument("--gx", default="{}")
    a = ap.parse_args()
    if a.mode == "ftgrid":
        print(json.dumps({**CARRIER_NODES[a.carrier], "ml": "none", **json.loads(a.gx)}, ensure_ascii=False))
        return
    nodes, tags = {"s": lambda: mode_s(a.stage), "r": lambda: mode_r(a.stage), "n": lambda: mode_n(a.stage), "b": mode_b}[a.mode]()
    json.dump(nodes, open(a.out, "w"), ensure_ascii=False, indent=0)
    json.dump(tags, open(a.out.replace(".json", "_tags.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(nodes)} узлов → {a.out}")


if __name__ == "__main__":
    main()
