"""
Grid 1h, часть 7, цикл 2, e·21 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.6 п. 1, вопрос пользователя «на 1h ситуаций для входа должно быть больше, чем на 2h —
свечей вдвое больше, или не так?»): число баров, баров режима узла (состояние «область») и сетапов (сигналы узла без ML по всей истории кадра, `raw_signals(window=False)` —
те же события, что у меток и порога гейта) по году и стороне — одни и те же узлы (параметры в барах ТФ) на 1h и на 2h, 36 пар. Без сделок.
    bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_setups_tf.py --nodes nodes_e_0a.json:0=F1а-фин nodes_e_21nw.json:0=F1а-обе-без-ширины --tfs 1h 2h \
        --out out/e_21/setups_tf
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from multiprocessing import Pool
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range import gc_stand as gs  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2021, 2022, 2023, 2024, 2025, 2026]


def count_pair(args: Tuple) -> List[Dict]:
    pair, tf, specs = args
    ctx = gs.build_ctx(pair, tf, YEARS)
    yrs = ctx["dates"].year.values
    rows = []
    for lab, node in specs:
        nd = gs.norm_node(node)
        ind = gs.indicators_for(ctx, nd)
        st = gs.gc.state_mask(ind, nd).values.astype(bool)
        lm, sm = gs.raw_signals(ctx, nd, ind, None, window=False)
        for y in YEARS:
            m = yrs == y
            rows.append({"node": lab, "tf": tf, "pair": pair, "year": int(y), "bars": int((m & ctx["valid"]).sum()) if "valid" in ctx else int(m.sum()),
                         "state": int((m & st).sum()), "L": int((m & lm).sum()), "S": int((m & sm).sum())})
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", nargs="+", required=True, help="<файл узлов от BASE>:<номер>=<подпись>")
    ap.add_argument("--tfs", nargs="+", default=["1h", "2h"])
    ap.add_argument("--out", required=True)
    ap.add_argument("--workers", type=int, default=3)
    a = ap.parse_args()
    specs = []
    for s in a.nodes:
        src, lab = s.split("=", 1)
        f, k = src.split(":")
        specs.append((lab, json.load(open(os.path.join(BASE, f)))[int(k)]))
    jobs = [(p, tf, specs) for tf in a.tfs for p in gs.PAIRS_ALL]
    rows: List[Dict] = []
    with Pool(a.workers) as pool:
        for r in pool.imap_unordered(count_pair, jobs):
            rows.extend(r)
    df = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    df.to_csv(os.path.join(BASE, a.out + ".csv"), index=False)
    g = df.groupby(["node", "tf", "year"])[["bars", "state", "L", "S"]].sum().reset_index()
    L = ["# e·21 — сетапы одного узла на 1h и на 2h (36 пар, параметры узла в барах ТФ; сетап — сигнал узла без ML)", "",
         "| узел | ТФ | год | баров | баров режима (доля) | сетапов лонг / шорт | всего | сетапов на 1000 баров |", "|---|---|---:|---:|---|---|---:|---:|"]
    for _, r in g.iterrows():
        tot = int(r["L"] + r["S"])
        L.append(f"| {r['node']} | {r['tf']} | {int(r['year'])} | {int(r['bars'])} | {int(r['state'])} ({r['state'] / max(r['bars'], 1):.1%}) | {int(r['L'])} / {int(r['S'])} | "
                 f"{tot} | {1000 * tot / max(r['bars'], 1):.1f} |")
    open(os.path.join(BASE, a.out + ".md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L))
    print("SETUPS_OK")


if __name__ == "__main__":
    main()
