"""
Grid 1h / 2h / 4h, часть 3, блок F: регрессия прототипа мульти-ТФ — сделки двух zip freqtrade 1:1 (пара, вход, выход, причина, P&L до 1e-6, ноги, плечо) на общих парах;
вывод: совпало / только в A / только в B, max |ΔP&L|, Σ, и строка SAME_OK | SAME_DIFF.
    python3 analytics/runs/grid_range/gv_ftcmp.py --a backtest_results/grid_1h4h_p3/gv_R1h.zip --b backtest_results/grid_1h4h/gh_F1a_A.zip [--pairs TRX LTC …] [--from 2022-01-01]
"""
from __future__ import annotations

import argparse
import json
import os
import zipfile
from typing import Dict, Tuple

ROOT = "/home/dev/trade"


def trades(path: str) -> Dict[Tuple, Tuple]:
    p = path if os.path.isabs(path) else os.path.join(ROOT, path)
    with zipfile.ZipFile(p) as z:
        name = [n for n in z.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        data = json.loads(z.read(name))
    out = {}
    for _, res in data["strategy"].items():
        for t in res["trades"]:
            ent = sum(1 for o in (t.get("orders") or []) if o.get("ft_is_entry"))
            out[(t["pair"].split("/")[0], t["open_date"][:19])] = (t["close_date"][:19], str(t["exit_reason"]), float(t["profit_abs"]), ent,
                                                                    float(t.get("leverage") or 0.0), str(t.get("enter_tag") or ""))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--a", required=True)
    ap.add_argument("--b", required=True)
    ap.add_argument("--pairs", nargs="*", default=None)
    ap.add_argument("--from", dest="since", default="")
    a = ap.parse_args()
    A, B = trades(a.a), trades(a.b)
    if a.pairs:
        A = {k: v for k, v in A.items() if k[0] in a.pairs}
        B = {k: v for k, v in B.items() if k[0] in a.pairs}
    if a.since:
        A = {k: v for k, v in A.items() if k[1] >= a.since}
        B = {k: v for k, v in B.items() if k[1] >= a.since}
    both = sorted(set(A) & set(B))
    same = [k for k in both if A[k][0] == B[k][0] and A[k][1] == B[k][1] and abs(A[k][2] - B[k][2]) < 1e-6 and A[k][3] == B[k][3]]
    dmax = max((abs(A[k][2] - B[k][2]) for k in both), default=0.0)
    onlyA, onlyB = sorted(set(A) - set(B)), sorted(set(B) - set(A))
    sa, sb = sum(v[2] for v in A.values()), sum(v[2] for v in B.values())
    ok = not onlyA and not onlyB and len(same) == len(both)
    print(f"A {a.a}: {len(A)} сделок, Σ {sa:.4f}; B {a.b}: {len(B)}, Σ {sb:.4f}; общих {len(both)}, совпали полностью {len(same)}, max |ΔP&L| {dmax:.2e}; "
          f"только A {len(onlyA)}, только B {len(onlyB)} → {'SAME_OK' if ok else 'SAME_DIFF'}")
    for k in onlyA[:5]:
        print("  только A:", k, A[k])
    for k in onlyB[:5]:
        print("  только B:", k, B[k])
    diff = [k for k in both if k not in same]
    for k in diff[:5]:
        print("  разные:", k, A[k], B[k])


if __name__ == "__main__":
    main()
