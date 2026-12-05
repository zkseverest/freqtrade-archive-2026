"""
Grid TF (фабрика Grid_TF_Compare, блок 3, бриф §2.4): (1) пер-парная стабильность знака финалистов — пара в плюсе в ≥ 3 годах из 4;
(2) персистентность ранга узлов: ρ Спирмена между Σ 2022–23 и Σ 2024–25 по узлам одного прогона (сетка осей одной конфигурации).
    python analytics/runs/grid_range/gt_stab.py --finalists t_7s_1 t_7s_2 t_7s_4 --persist t_4_1a t_4_1b t_4_2 t_4_4a t_4_4b --out out/t_7/stab
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
PAIRS = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
YEARS = [2022, 2023, 2024, 2025]


def tags_of(tag: str) -> list:
    p = os.path.join(BASE, f"nodes_{tag}_tags.json")
    return json.load(open(p)) if os.path.exists(p) else []


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--finalists", nargs="*", default=[])
    ap.add_argument("--persist", nargs="*", default=[])
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    L = ["#### Стабильность знака по парам (финалисты): Σ по годам 2022 / 23 / 24 / 25, лет в плюсе", "",
         "| финалист | " + " | ".join(PAIRS) + " | пар с ≥ 3 годами в плюсе |", "|---|" + "---|" * (len(PAIRS) + 1)]
    for tag in a.finalists:
        tr = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        tr = tr[tr["pair"].isin(PAIRS) & tr["year"].isin(YEARS)]
        tg = tags_of(tag)
        for k in sorted(tr["node"].unique()):
            t = tr[tr["node"] == k]
            cells, ok = [], 0
            for p in PAIRS:
                s = [float(t[(t["pair"] == p) & (t["year"] == y)]["pnl"].sum()) for y in YEARS]
                pos = sum(v > 0 for v in s)
                ok += int(pos >= 3)
                cells.append(f"{pos}/4 ({sum(s) / 4:+.0f})")
            lab = tg[k].split(" — ")[0] if k < len(tg) else f"{tag}#{k}"
            L.append(f"| {lab} | " + " | ".join(cells) + f" | {ok} / {len(PAIRS)} |")
    L += ["", "В ячейке: лет в плюсе / 4 (USDT/год пары).", "", "#### Персистентность ранга узлов: ρ Спирмена Σ 2022–23 ↔ Σ 2024–25 (узлы одного прогона)", "",
          "| прогон | узлов | ρ | топ-3 по 2022–23 → их места в 2024–25 |", "|---|---:|---:|---|"]
    for tag in a.persist:
        tr = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        tr = tr[tr["pair"].isin(PAIRS) & tr["year"].isin(YEARS)]
        g1 = tr[tr["year"].isin([2022, 2023])].groupby("node")["pnl"].sum()
        g2 = tr[tr["year"].isin([2024, 2025])].groupby("node")["pnl"].sum()
        nodes = sorted(set(g1.index) | set(g2.index))
        s1, s2 = g1.reindex(nodes, fill_value=0.0), g2.reindex(nodes, fill_value=0.0)
        rho = float(pd.Series(s1.values).rank().corr(pd.Series(s2.values).rank()))
        r1 = s1.rank(ascending=False)
        r2 = s2.rank(ascending=False)
        top = r1.sort_values().index[:3]
        L.append(f"| {tag} | {len(nodes)} | {rho:+.2f} | " + ", ".join(f"#{k}: {int(r1[k])} → {int(r2[k])}" for k in top) + " |")
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out + ".md", "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
