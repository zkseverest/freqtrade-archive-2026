"""
Grid 1h, часть 7, цикл 3 (бриф §2.7 п. 2–3): осмотр пула ML-голов — группа mk__* кэша (общерыночные / «пара против рынка»), признаки положения в области (g_pos / ga_*),
наборы Q* цикла 2 (сколько mk__* / ga_* в них), наборы A* (все бары) и метки популяций (б) / (в) для extw12.
    bash runs/grid_1h4h_p7/run_py2.sh analytics/runs/grid_range/ge_c3_insp.py
"""
from __future__ import annotations

import json
import os
import sys

import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ge_pool as gp  # noqa: E402


def main() -> None:
    keep = json.load(open(os.path.join(gp.ML, "pool_features_1h.json")))["keep"]
    pool = gp.pool_features()
    p2 = gp.pool2(pool)
    print("pool", len(pool), "pool2", len(p2), "keep", len(keep))
    print("mk__:", [f for f in pool if f.startswith("mk")])
    print("pos / area:", [f for f in pool if "pos" in f or f.startswith(("ga_", "g_"))])
    allc = pd.read_feather(os.path.join(gp.CACHE, "BTC.feather")).columns.tolist()
    print("cache mk__ (all cols):", [c for c in allc if c.startswith("mk")])
    print("cache g_pos-like:", [c for c in allc if "pos" in c][:30])
    sets = json.load(open(os.path.join(gp.BASE, "out", "e_2", "sets_f1a.json")))
    print("sets:", sorted(sets.keys()))
    for st in ("Q10", "Q15", "Q25", "Q15nv", "Q15_noga"):
        for h in ("cont_p50", "cont_p80", "extw12"):
            v = sets.get(st, {}).get(h, [])
            print(st, h, len(v), "mk:", [x for x in v if x.startswith("mk")], "ga/pos:", [x for x in v if x.startswith("ga_") or "pos" in x])
    for st in ("A10", "A15"):
        print(st, {k: [x for x in v if x.startswith("mk")] for k, v in sets.get(st, {}).items()})
    for lid in ("f1a_any", "f1anw"):
        d = os.path.join(gp.BASE, "out", "e_lab", lid)
        if os.path.isdir(d):
            cols = pd.read_feather(os.path.join(d, "BTC.feather")).columns.tolist()
            print(lid, cols)
            mp = os.path.join(d, "_meta.json")
            if os.path.exists(mp):
                m = json.load(open(mp))
                print(lid, "meta keys", list(m.keys()), m.get("purge_bars"))
    f = pd.read_feather(os.path.join(gp.FEAT, "BTC.feather")).columns.tolist()
    print("e_feat", len(f), [c for c in f if not c.startswith("ix_")])
    fa = os.path.join(gp.BASE, "out", "e_feat_all", "BTC.feather")
    if os.path.exists(fa):
        print("e_feat_all", pd.read_feather(fa).columns.tolist())
    print("pred_h:", sorted(x for x in os.listdir(gp.PRED) if x.startswith("e_")))


if __name__ == "__main__":
    main()
