"""
Grid-Range M, блок Б: таблица «вес × маска × прореживание» (бриф §8) по выжимкам стенда — опорная точка (дамп блока А, вес 1, маска any, sub 1.0;
`out/m1_A1_<носитель>/digest.csv`) и варианты `out/m1_B_<вариант>/digest.csv`. Ячейка: мин. PF · USDT/год · доля сделок; ✓ — гейт M и «против носителя»,
M — только гейт M.

    bash runs/run_py.sh analytics/runs/grid_range/gl_B_table.py [--variants w3 w10 w30 sub25 mgw mall mg]
Выход: out/m1_B_table.md
"""
from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd

OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out"
GATES = ["veto:mae_13:0.3", "veto:mae_13:0.4", "abs:mae_13:1.5", "abs:mae_13:2.0", "veto:mae_24:0.3", "abs:mae_24:1.5"]
CARRIERS = ["k6", "gw", "gn", "g"]
NAMES = {"ref": "опорная (вес 1, маска объединения, sub 1.0)", "w3": "вес 3", "w10": "вес 10", "w30": "вес 30", "sub25": "прочие бары 25 % (вес × 4)",
         "mgw": "признаки под широкий сетап gw", "mall": "признаки под рынок (все бары)", "mg": "признаки под строгий сетап g"}


def cell(r: pd.Series) -> str:
    both = str(r["gateM"]) == "True" and str(r["vs_pass"]) == "True"
    m = str(r["gateM"]) == "True"
    return f"{r['PFmin']:.2f} · {r['usd_yr']:+.0f} · {r['N_share']:.2f}{' ✓' if both else (' M' if m else '')}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--variants", nargs="+", default=["w3", "w10", "w30", "sub25", "mgw", "mall", "mg"])
    a = ap.parse_args()
    out = []
    for c in CARRIERS:
        rows = []
        ref = pd.read_csv(os.path.join(OUT_DIR, f"m1_A1_{c}", "digest.csv")).set_index("ml")
        for v in ["ref"] + a.variants:
            if v == "ref":
                d = ref
            else:
                p = os.path.join(OUT_DIR, f"m1_B_{v}", "digest.csv")
                if not os.path.exists(p):
                    continue
                d = pd.read_csv(p)
                d = d[d["carrier"] == c].set_index("ml")
            r = {"вариант": NAMES.get(v, v)}
            for g in GATES:
                r[g] = cell(d.loc[g]) if g in d.index else ""
            rows.append(r)
        df = pd.DataFrame(rows)
        cols = list(df.columns)
        lines = [f"\n### носитель {c}\n", "| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
        for _, rr in df.iterrows():
            lines.append("| " + " | ".join(str(x) for x in rr.values) + " |")
        out.append("\n".join(lines))
    text = "\n".join(out)
    open(os.path.join(OUT_DIR, "m1_B_table.md"), "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
