"""
Grid 1h / 4h, часть 4, блок S («ИЛИ», бриф §2.4): вклад каждого сетапа объединения по годам и пересечения — по колонке setup сделок стенда (биты токенов combo в порядке записи:
бит 0 — core, далее добавленные сетапы). По узлу «ИЛИ» × комбинации битов (только core / только добавленный / оба) × год IS: N, Σ, PF.
    bash runs/grid_1h4h_p4/run_py.sh analytics/runs/grid_range/gs_or.py --runs s_5oa1 s_5oa9 s_5ob0 s_5ob9 --out s_5/or_contrib
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2022, 2023, 2024, 2025]


def pf(x: np.ndarray) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else (float("inf") if g > 0 else float("nan"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    L = ["# «ИЛИ» сетапов — вклад и пересечения (s·5, группа o)", "", "Ячейка: N · Σ · PF; биты — какие сетапы сработали на сигнальном баре сделки.", ""]
    for run in a.runs:
        t = pd.read_feather(os.path.join(BASE, "out", run, "trades.feather"))
        nodes = pd.read_csv(os.path.join(BASE, "out", run, "nodes.csv"))
        tags = json.load(open(os.path.join(BASE, f"nodes_{run}_tags.json")))
        for k in range(1, len(nodes)):
            combo = str(nodes.loc[k, "combo"])
            toks = combo.split("+")
            tk = t[(t["node"] == k) & t["year"].isin(YEARS)]
            L += [f"## {run}#{k} {tags[k]} (`{combo}`)", "", "| сетапы | " + " | ".join(str(y) for y in YEARS) + " | IS |", "|---|" + "---|" * (len(YEARS) + 1)]
            for b in sorted(tk["setup"].unique()):
                name = " И ".join(toks[i] for i in range(len(toks)) if (int(b) >> i) & 1) or "—"
                tb = tk[tk["setup"] == b]
                cells = []
                for y in YEARS:
                    x = tb.loc[tb["year"] == y, "pnl"].values
                    cells.append(f"{len(x)} · {x.sum():+.0f} · {pf(x):.2f}" if len(x) else "—")
                x = tb["pnl"].values
                L.append(f"| {name} | " + " | ".join(cells) + f" | {len(x)} · {x.sum():+.0f} · {pf(x):.2f} |")
            L.append("")
    os.makedirs(os.path.dirname(os.path.join(BASE, "out", a.out)), exist_ok=True)
    with open(os.path.join(BASE, "out", a.out + ".md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"готово: out/{a.out}.md")


if __name__ == "__main__":
    main()
