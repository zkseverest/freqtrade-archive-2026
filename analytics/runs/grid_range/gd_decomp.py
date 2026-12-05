"""
Grid 1h / 2h / 4h, часть 6 (бриф `agent/factory/briefs/Grid_1h4h_P6_2026-10.md` §2.1 A4 (г), §2.2 B3): разложение узла-фильтра против опоры по годам и сторонам —
«общие» (сделка опоры осталась: пара, бар сигнала, сторона), «отрезанные» (есть у опоры, нет у узла), «новые» (есть у узла, нет у опоры — перецепление цепочки):
N, доля отрезанных от сделок опоры, Σ, PF. Для блока B (докупки) — режим --legs: Σ и PF ног 2–3 «разрешённых / запрещённых» по колонке ног стенда (legs_h).
    python analytics/runs/grid_range/gd_decomp.py --pairs "d_4a:1=d_4a:0:вето MAJ" --out out/d_4/decomp
"""
from __future__ import annotations

import argparse
import os
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"


def load(spec: str) -> pd.DataFrame:
    tag, node = spec.split(":")
    t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
    return t[t["node"] == int(node)].copy()


def pf(x: pd.Series) -> float:
    g, l = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return g / l if l > 0 else (np.inf if g > 0 else np.nan)


def stats(t: pd.DataFrame) -> str:
    if len(t) == 0:
        return "0 · — · —"
    return f"{len(t)} · {t['pnl'].sum():+.0f} · {pf(t['pnl']):.2f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", nargs="+", required=True, help="<узел>=<опора>[:метка]")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    L: List[str] = []
    rows: List[Dict] = []
    for p in a.pairs:
        left, right = p.split("=", 1)
        rp = right.split(":")
        ref, label = ":".join(rp[:2]), ":".join(rp[2:])
        tn, tr = load(left), load(ref)
        kn = set(zip(tn["pair"], tn["i"].astype(int), tn["side"].astype(int)))
        kr = set(zip(tr["pair"], tr["i"].astype(int), tr["side"].astype(int)))
        tr["_k"] = list(zip(tr["pair"], tr["i"].astype(int), tr["side"].astype(int)))
        tn["_k"] = list(zip(tn["pair"], tn["i"].astype(int), tn["side"].astype(int)))
        cut = tr[~tr["_k"].isin(kn)]
        kept = tr[tr["_k"].isin(kn)]
        new = tn[~tn["_k"].isin(kr)]
        L.append(f"## {left} против {ref} — {label}\n")
        L.append("| год | сторона | сделок опоры | отрезано (N · Σ · PF) | доля отрезанных | осталось (N · Σ · PF) | новые (N · Σ · PF) |")
        L.append("|---|---|---:|---|---:|---|---|")
        for y in sorted(tr["year"].unique()):
            for sd, nm in ((1, "лонг"), (-1, "шорт"), (0, "обе")):
                f = (lambda d: d[(d["year"] == y) & ((d["side"] == sd) if sd else True)])
                n_ref = len(f(tr))
                share = len(f(cut)) / n_ref if n_ref else np.nan
                L.append(f"| {y} | {nm} | {n_ref} | {stats(f(cut))} | {share:.1%} | {stats(f(kept))} | {stats(f(new))} |")
                rows.append({"node": left, "ref": ref, "label": label, "year": int(y), "side": nm, "n_ref": n_ref, "n_cut": len(f(cut)),
                             "cut_pnl": float(f(cut)["pnl"].sum()), "cut_pf": pf(f(cut)["pnl"]) if len(f(cut)) else np.nan, "share_cut": share,
                             "n_new": len(f(new)), "new_pnl": float(f(new)["pnl"].sum())})
        L.append("")
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    with open(os.path.join(BASE, a.out + ".md"), "w") as fh:
        fh.write("\n".join(L) + "\n")
    pd.DataFrame(rows).to_csv(os.path.join(BASE, a.out + ".csv"), index=False)
    print(f"готово: {a.out}.md ({len(a.pairs)} пар)")


if __name__ == "__main__":
    main()
