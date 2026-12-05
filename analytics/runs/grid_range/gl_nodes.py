"""
Grid-Range M: узлы стенда носителей (= `grid_labels.CARRIERS`, бриф `Grid_Range_ML_2026-10.md` §2) и генератор узлов «носитель × гейт ml».

    python analytics/runs/grid_range/gl_nodes.py --out <nodes.json> --carriers g gw --ml none base_dp veto:mae_8:0.4 ...
Выход: <nodes.json> (список узлов стенда) и <nodes>_tags.json (метка «носитель|ml»).
"""
from __future__ import annotations

import argparse
import json
from typing import Dict, List

# финалист G (стенд `out/stops_g` узел 0; узел 20 — К3)
G: Dict = {"trigger": "bb", "regime": "va", "mean_mode": "sma20", "confirm": "pin", "confirm_win": 2, "vol_min": 0.5, "vp_n": 50, "unit": "pct",
           "step": 0.75, "max_adds": 3, "aux_exit": "hold", "add_cond": "always", "level_mode": "step", "sl_mode": "atr", "sl": 3.5, "hb": 96}
GW: Dict = {**G, "confirm": "off", "confirm_win": 0}
CARRIER_NODES: Dict[str, Dict] = {
    "g": dict(G),
    "k1": {**G, "vol_min": 0.65},
    "k3": {**G, "vol_min": 0.65, "step": 1.25, "max_adds": 2},
    "gw": dict(GW),
    "gn": {**GW, "vol_min": 0.65},
    "k6": {**GW, "vol_min": 0.65, "sides": "long"},
    # блок В (ось ранга носителя 0.8; голов rg / dg и масок в кэше нет — только рыночные головы и правила)
    "g8": {**G, "vol_min": 0.8},
    "gw8": {**GW, "vol_min": 0.8},
    "k6_8": {**GW, "vol_min": 0.8, "sides": "long"},
    # итерация 9 (14.10, «невидимый график»): К6 с решёткой К3 (1.25 % × 2); gn8 (gn с рангом 0.8, обе стороны) = gw8
    "k6g": {**GW, "vol_min": 0.65, "sides": "long", "step": 1.25, "max_adds": 2},
}


def make(carriers: List[str], mls: List[str]) -> List[Dict]:
    return [{**CARRIER_NODES[k], "ml": m} for k in carriers for m in mls]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--carriers", nargs="+", default=[])
    ap.add_argument("--ml", nargs="+", default=["none"])
    ap.add_argument("--tagged", nargs="*", default=None, help="узлы списком «носитель|ml» (вместо произведения --carriers × --ml)")
    a = ap.parse_args()
    if a.tagged:
        tags = list(a.tagged)
        nodes = [{**CARRIER_NODES[t.split("|", 1)[0]], "ml": t.split("|", 1)[1]} for t in tags]
    else:
        nodes = make(a.carriers, a.ml)
        tags = [f"{k}|{m}" for k in a.carriers for m in a.ml]
    json.dump(nodes, open(a.out, "w"), ensure_ascii=False, indent=0)
    json.dump(tags, open(a.out.replace(".json", "_tags.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(nodes)} узлов → {a.out}")


if __name__ == "__main__":
    main()
