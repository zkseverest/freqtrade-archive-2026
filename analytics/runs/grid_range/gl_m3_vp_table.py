"""
Grid-Range m3 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §10.2 П4): окно области стоимости длиннее текущего — vp_n {50 (опорный), 55, 60, 70, 80}
на № 9 (GW8), № 7 и № 10 (К6_8), № 6 и № 8 (К6); стенд `m3_vp` (slip 0.02 %, 2022–2026).

    python3 gl_m3_vp_table.py nodes --out analytics/runs/grid_range/nodes_m3_vp.json        # узлы (vp_n — внешний цикл), только stdlib
    bash runs/run_py.sh analytics/runs/grid_range/gl_m3_vp_table.py table --tag m3_vp --tags analytics/runs/grid_range/nodes_m3_vp_tags.json

«Длиннее окно улучшает» = при vp_n > 50 Σ IS и мин. PF не хуже, maxDD хуже не более чем на 10 % (против 50) и то же у соседней точки сетки (≥ 2 соседних точек);
одиночная точка — артефакт. Выход: out/m3/vp_table.md / .csv.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out"
VP = [50, 55, 60, 70, 80]
VP_NODES = [9, 7, 10, 6, 8]


def better(r: Dict, b: Dict) -> bool:
    return r["S_IS"] >= b["S_IS"] and r["PFmin"] >= b["PFmin"] and r["DD"] <= 1.10 * b["DD"]


def mode_nodes(out: str) -> None:
    from gl_m2_nodes import TOP15
    from gl_nodes import CARRIER_NODES
    nodes, tags = [], []
    for v in VP:                                     # vp_n — внешний цикл (кэш индикаторов стенда ≤ 6 таблиц на пару)
        for n in VP_NODES:
            t = next(x for x in TOP15 if x[0] == n)
            nodes.append({**CARRIER_NODES[t[1]], "vp_n": v, "ml": t[2]})
            tags.append(f"{n}|{t[1]}|{t[2]}|{v}")
    json.dump(nodes, open(out, "w"), ensure_ascii=False, indent=0)
    json.dump(tags, open(out.replace(".json", "_tags.json"), "w"), ensure_ascii=False, indent=0)
    print(f"{len(nodes)} узлов → {out}")


def mode_table(tag: str, tags_path: str) -> None:
    import pandas as pd
    from gl_digest import node_row
    from gl_m2_nodes import TOP15
    tr = pd.read_feather(os.path.join(OUT_DIR, tag, "trades.feather"))
    tags: List[str] = json.load(open(tags_path))
    rows = []
    for k, t in enumerate(tags):
        n, car, ml, vp = t.split("|")
        r = {"num": int(n), "item": f"{car}|{ml}", "vp": int(vp)}
        r.update(node_row(tr[tr["node"] == k]))
        rows.append(r)
    df = pd.DataFrame(rows)
    L = [f"# Grid-Range m3 §10.2 П4 — окно области стоимости длиннее 50 (стенд {tag}, slip 0.02 %; 50 баров = 100 ч — опорное)", "",
         "«лучше 50» — Σ IS и мин. PF не хуже, maxDD ≤ +10 %; «плато» — то же у соседней точки сетки (55–60–70–80).", ""]
    verdict = []
    n_imp = 0
    for num in VP_NODES:
        g = df[df["num"] == num].set_index("vp").reindex(VP)
        b = g.loc[50].to_dict()
        imp = {v: better(g.loc[v].to_dict(), b) for v in VP if v != 50}
        w = next(x for x in TOP15 if x[0] == num)
        L.append(f"### № {num} {w[3]} [{w[1]} · {w[2]}]\n")
        L.append("| vp_n | PF 22 / 23 / 24 / 25 | мин | Σ IS | N/год | maxDD | Σ/DD | 2026 | M | лучше 50 | плато |")
        L.append("|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|")
        plateau = []
        longer = [v for v in VP if v > 50]
        for i, v in enumerate(VP):
            r = g.loc[v]
            pl = ""
            if v > 50 and imp[v]:
                j = longer.index(v)
                nb = [longer[x] for x in (j - 1, j + 1) if 0 <= x < len(longer)]
                ok = any(imp[x] for x in nb)
                pl = "✓" if ok else "✗"
                if ok:
                    plateau.append(v)
            sdd = r["S_IS"] / r["DD"] if r["DD"] else float("nan")
            L.append(f"| {v}{' (опорн.)' if v == 50 else ''} | {r['PF2022']:.2f} / {r['PF2023']:.2f} / {r['PF2024']:.2f} / {r['PF2025']:.2f} | {r['PFmin']:.2f} | "
                     f"{r['S_IS']:+.0f} | {r['N_yr']:.0f} | {r['DD']:.0f} | {sdd:.1f} | {r['S2026']:+.0f} | {'✓' if r['gateM'] else '✗'} | "
                     f"{'' if v == 50 else ('✓' if imp[v] else '✗')} | {pl} |")
        n_imp += bool(plateau)
        verdict.append(f"- № {num}: «лучше 50» — {', '.join(str(v) for v in longer if imp[v]) or 'нет'}; плато — {', '.join(map(str, plateau)) or 'нет'}")
        L.append("")
    L.append(f"## Итог (правило §10.2 П4): плато длиннее 50 у {n_imp} из {len(VP_NODES)} узлов\n")
    L += verdict
    md = "\n".join(L)
    os.makedirs(os.path.join(OUT_DIR, "m3"), exist_ok=True)
    df.to_csv(os.path.join(OUT_DIR, "m3", "vp_table.csv"), index=False)
    open(os.path.join(OUT_DIR, "m3", "vp_table.md"), "w").write(md)
    print(md)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("mode", choices=["nodes", "table"])
    ap.add_argument("--out", default=None)
    ap.add_argument("--tag", default="m3_vp")
    ap.add_argument("--tags", default=None)
    a = ap.parse_args()
    if a.mode == "nodes":
        mode_nodes(a.out)
    else:
        mode_table(a.tag, a.tags)


if __name__ == "__main__":
    main()
