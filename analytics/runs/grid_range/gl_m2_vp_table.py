"""
Grid-Range m2 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §9.3): окно области стоимости vp_n {12 … 60} (текущее 50 = 100 ч) — таблица по стенду `m2_vp`.

По узлу (база / узел сводки) и vp_n: PF по годам IS, Σ IS, N/год, maxDD, 2026, гейт M. «Окно короче улучшает» при vp_n < 50: Σ IS и мин. PF не хуже, maxDD хуже не более
чем на 10 % (против vp_n 50) — и то же у соседей по сетке (у крайнего 12 — у одного соседа); одиночная точка — артефакт.

    bash runs/run_py.sh analytics/runs/grid_range/gl_m2_vp_table.py --tag m2_vp --tags analytics/runs/grid_range/nodes_m2_vp_tags.json
Выход: out/m2/vp_table.md, out/m2/vp_table.csv.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_digest import node_row  # noqa: E402

OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out"
VP = [12, 18, 24, 30, 36, 40, 50, 60]
NAMES: Dict[str, str] = {"g|none": "база G", "k1|none": "база К1", "k3|none": "база К3", "k6|none": "база К6",
                         "k1|veto:ref_mae:0.4": "№1 К1 + ATR % 40 %", "g|veto:ref_mae:0.5": "№3 G + ATR % 50 %",
                         "k6|veto:ref_volrank:0.3+veto:mae_13:0.3": "№8 К6 + ранг + MAE-вето", "gw8|abs:mae_13:1.5": "№9 GW8 + MAE ≤ 1.5 ATR",
                         "k3|seek:ext_12:0.3+veto:hold_13:0.4": "№11 К3 + экстремум 12 + дно 13", "k3|seek:ext_3:0.3": "№15 К3 + экстремум 3"}


def better(r: Dict, b: Dict) -> bool:
    return r["S_IS"] >= b["S_IS"] and r["PFmin"] >= b["PFmin"] and r["DD"] <= 1.10 * b["DD"]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", default="m2_vp")
    ap.add_argument("--tags", required=True)
    a = ap.parse_args()
    tr = pd.read_feather(os.path.join(OUT_DIR, a.tag, "trades.feather"))
    tags: List[str] = json.load(open(a.tags))
    rows = []
    for k, tag in enumerate(tags):
        car, ml, vp = tag.split("|")
        r = {"item": f"{car}|{ml}", "name": NAMES.get(f"{car}|{ml}", f"{car}|{ml}"), "vp": int(vp)}
        r.update(node_row(tr[tr["node"] == k]))
        rows.append(r)
    df = pd.DataFrame(rows)
    os.makedirs(os.path.join(OUT_DIR, "m2"), exist_ok=True)
    L = ["# Grid-Range m2 §9.3 — окно области стоимости vp_n (стенд m2_vp, slip 0.02 %; 50 баров = 100 ч — текущее)", "",
         "Ячейка: PF 22 / 23 / 24 / 25 · Σ IS · N/год · maxDD · 2026 · M. «лучше 50» — Σ и мин. PF не хуже, DD ≤ +10 %; «плато» — то же у соседей по сетке.", ""]
    verdict = []
    for item, g in df.groupby("item", sort=False):
        g = g.set_index("vp").reindex(VP)
        b = g.loc[50].to_dict()
        imp = {v: better(g.loc[v].to_dict(), b) for v in VP if v != 50}
        L.append(f"### {g['name'].iloc[0]} [{item}]\n")
        L.append("| vp_n | PF 22 / 23 / 24 / 25 | мин | Σ IS | N/год | maxDD | Σ/DD | 2026 | M | лучше 50 | плато |")
        L.append("|---:|---|---:|---:|---:|---:|---:|---:|---|---|---|")
        plateau_any = False
        for i, v in enumerate(VP):
            r = g.loc[v]
            pl = ""
            if v < 50 and imp[v]:
                nb = [VP[j] for j in (i - 1, i + 1) if 0 <= j < len(VP) and VP[j] < 50]
                pl_ok = all(imp[x] for x in nb) if nb else False
                plateau_any |= pl_ok
                pl = "✓" if pl_ok else "✗"
            sdd = r["S_IS"] / r["DD"] if r["DD"] else float("nan")
            L.append(f"| {v}{' (тек.)' if v == 50 else ''} | {r['PF2022']:.2f} / {r['PF2023']:.2f} / {r['PF2024']:.2f} / {r['PF2025']:.2f} | {r['PFmin']:.2f} | "
                     f"{r['S_IS']:+.0f} | {r['N_yr']:.0f} | {r['DD']:.0f} | {sdd:.1f} | {r['S2026']:+.0f} | {'✓' if r['gateM'] else '✗'} | "
                     f"{'' if v == 50 else ('✓' if imp[v] else '✗')} | {pl} |")
        n_short_m = int(sum(bool(g.loc[v, "gateM"]) for v in VP if v < 50))
        verdict.append(f"- {g['name'].iloc[0]}: гейт M при vp_n < 50 — {n_short_m} из 6; «лучше 50» — "
                       f"{', '.join(str(v) for v in VP if v < 50 and imp[v]) or 'нет'}; плато короче 50 — {'да' if plateau_any else 'нет'}; vp_n 60 — "
                       f"{'лучше' if imp[60] else 'не лучше'}")
        L.append("")
    L.append("## Итог по узлам (правило §9.3)\n")
    L += verdict
    md = "\n".join(L)
    df.to_csv(os.path.join(OUT_DIR, "m2", "vp_table.csv"), index=False)
    open(os.path.join(OUT_DIR, "m2", "vp_table.md"), "w").write(md)
    print(md)


if __name__ == "__main__":
    main()
