"""
Grid-Range, фабрика f1: сводка «правило против носителя» по двум меркам брифа §3:
  ось   — PF выше носителя в ≥ 3 годах из 4 (плато смотрит директор по соседям);
  группа — Σ группы выше, чем у носителя, И Σ остальных пар не ниже, чем у носителя, в ≥ 3 годах из 4 (одни и те же годы).
Носитель — узел --base (по умолчанию 0) того же прогона стенда.

    python3 analytics/runs/grid_range/rule_table.py --dir analytics/runs/grid_range/out/f1_2 --tags analytics/runs/grid_range/nodes_f1_2_tags.json \
        --group HBAR BNB ZEC BTC ADA ETH [--base 0] [--out .../rules.md]
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd

YEARS = [2022, 2023, 2024, 2025]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--group", nargs="*", default=[])
    ap.add_argument("--base", type=int, default=0)
    ap.add_argument("--side", default="both")
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    tags = json.load(open(a.tags))
    s = pd.read_csv(os.path.join(a.dir, "summary.csv"))
    s = s[s["side"] == a.side]
    pr = pd.read_csv(os.path.join(a.dir, "pairs.csv"))
    grp = set(a.group)

    def pfs(k: int) -> list:
        sk = s[s["node"] == k]
        out = []
        for y in YEARS:
            v = sk[sk["year"].astype(str) == str(y)]["PF"]
            out.append(float(v.iloc[0]) if len(v) and pd.notna(v.iloc[0]) else np.nan)
        return out

    def gsum(k: int, in_grp: bool) -> list:
        t = pr[(pr["node"] == k) & (pr["pair"].isin(grp) == in_grp)]
        return [float(t.loc[t["year"] == y, "sum"].sum()) for y in YEARS]

    b_pf, b_g, b_o = pfs(a.base), gsum(a.base, True), gsum(a.base, False)
    head = ("| узел | правило | PF 2022 / 23 / 24 / 25 | мин | Σ | N | ног | maxDD | ось: лет PF > носителя |"
            + (" группа Σ по годам | остальные Σ по годам | группа: лет «лучше и остальные не хуже» |" if grp else ""))
    lines = [f"# Правила против носителя (узел {a.base}) · {a.dir} · сторона {a.side}", "", head,
             "|---|---|---|---:|---:|---:|---:|---:|---:|" + ("---|---|---:|" if grp else "")]
    nodes = sorted(s["node"].unique())
    for k in nodes:
        p = pfs(k)
        al = s[(s["node"] == k) & (s["year"] == "all")]
        if al.empty or int(al["N"].iloc[0]) == 0:
            lines.append(f"| {k} | {tags[k] if k < len(tags) else k} | нет сделок |")
            continue
        al = al.iloc[0]
        up = sum(1 for x, y in zip(p, b_pf) if np.isfinite(x) and np.isfinite(y) and x > y + 1e-9)
        row = (f"| {k} | {tags[k] if k < len(tags) else k} | {' / '.join(f'{v:.2f}' for v in p)} | {np.nanmin(p):.2f} | {al['sum']:.0f} | {int(al['N'])} | "
               f"{al['legs']:.2f} | {al['maxDD']:.0f} | {'—' if k == a.base else f'{up} / 4'} |")
        if grp:
            g, o = gsum(k, True), gsum(k, False)
            ok = sum(1 for i in range(4) if g[i] > b_g[i] + 1e-9 and o[i] >= b_o[i] - 1e-9)
            row += (f" {' / '.join(f'{v:+.0f}' for v in g)} | {' / '.join(f'{v:+.0f}' for v in o)} | "
                    f"{'—' if k == a.base else f'{ok} / 4' + (' ✓' if ok >= 3 else '')} |")
        lines.append(row)
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
