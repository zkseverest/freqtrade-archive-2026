"""
Grid-Range M, блок А — сводные таблицы по выжимкам стенда `out/<префикс>_<носитель>/digest.csv` (бриф §8):
  1) лестница по носителям: база → лучшее правило (ref / nref) → лучший ML-гейт каждой семьи (сортировка: проход обоих правил, Σ IS);
  2) «горизонт × величина» для mae / hold (veto по q и abs по h): мин. PF · USDT/год · доля сделок — по носителям --show;
  3) «правило вместо модели» при той же квантили q: лучшая голова семьи (по H) против ref_mae / ref_volrank / ref_hold (Σ IS, мин. PF).

    bash runs/run_py.sh analytics/runs/grid_range/gl_A_tables.py --prefix m1_A1 [--carriers g k1 k3 gw gn k6] [--show g gw]
Выход: out/<префикс>_tables.md (печать — то же).
"""
from __future__ import annotations

import argparse
import os
from typing import List

import numpy as np
import pandas as pd

OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out"


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else str(v) for v in r.values) + " |")
    return "\n".join(lines)


def cell(r: pd.Series) -> str:
    return f"{r['PFmin']:.2f} · {r['usd_yr']:+.0f} · {r['N_share']:.2f}{' ✓' if r['gateM'] and r['vs_pass'] else (' M' if r['gateM'] else '')}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--prefix", required=True)
    ap.add_argument("--carriers", nargs="+", default=["g", "k1", "k3", "gw", "gn", "k6"])
    ap.add_argument("--show", nargs="+", default=["g", "gw"])
    a = ap.parse_args()
    parts = []
    for c in a.carriers:
        p = os.path.join(OUT_DIR, f"{a.prefix}_{c}", "digest.csv")
        if os.path.exists(p):
            parts.append(pd.read_csv(p))
    df = pd.concat(parts, ignore_index=True)
    df["gateM"] = df["gateM"].astype(str) == "True"
    df["vs_pass"] = df["vs_pass"].astype(str) == "True"
    df["both"] = df["gateM"] & df["vs_pass"]
    out: List[str] = []
    # 1) лестница
    rows = []
    keep = ["carrier", "ml", "N_yr", "PF2022", "PF2023", "PF2024", "PF2025", "PFmin", "usd_yr", "DD", "roc", "S2026", "N_share", "gateM", "vs_pass"]
    for c in a.carriers:
        dc = df[df["carrier"] == c]
        if dc.empty:
            continue
        rows.append(dc[dc["ml"] == "none"][keep])
        rules = dc[dc["family"] == "правило"].sort_values(["both", "S_IS"], ascending=False).head(1)
        rows.append(rules[keep])
        ml = dc[~dc["family"].isin(["none", "base_dp", "правило"])]
        for fam, g in ml.groupby("family"):
            rows.append(g.sort_values(["both", "gateM", "S_IS"], ascending=False).head(1)[keep])
    lad = pd.concat(rows)
    out.append(f"## 1. Лестница по носителям (база → лучшее правило → лучший гейт каждой семьи голов; сид 42; IS 2022–2025; 2026 — справка)\n")
    out.append(md(lad))
    n_both = df[~df["family"].isin(["правило", "none", "base_dp"])].groupby("carrier")["both"].sum()
    n_both_r = df[df["family"] == "правило"].groupby("carrier")["both"].sum()
    out.append("\nПроходов обоих правил (гейт M и «против носителя»): ML — " + ", ".join(f"{k} {int(v)}" for k, v in n_both.items())
               + "; правила — " + ", ".join(f"{k} {int(v)}" for k, v in n_both_r.items()))
    # 2) горизонт × величина
    for fam, qs, hs in (("mae", (0.3, 0.4, 0.5), (0.5, 1.0, 1.5, 2.0)), ("hold", (0.3, 0.4, 0.5), (0.0, 0.5, 1.0))):
        for c in a.show:
            dc = df[df["carrier"] == c].set_index("ml")
            tab = []
            for H in (5, 8, 13, 24):
                r = {"H": H}
                for q in qs:
                    k = f"veto:{fam}_{H}:{q}"
                    r[f"veto q{q}"] = cell(dc.loc[k]) if k in dc.index else ""
                for h in hs:
                    k = f"abs:{fam}_{H}:{h}"
                    r[f"abs h{h}"] = cell(dc.loc[k]) if k in dc.index else ""
                tab.append(r)
            out.append(f"\n## 2. {fam}: горизонт H × величина порога — носитель {c} (ячейка: мин. PF · USDT/год · доля сделок; ✓ — оба правила, M — только гейт M)\n")
            out.append(md(pd.DataFrame(tab)))
    # 3) правило вместо модели при той же q
    tab = []
    for c in a.carriers:
        dc = df[df["carrier"] == c].set_index("ml")
        for q in (0.3, 0.4, 0.5):
            r = {"носитель": c, "q": q}
            for fam, rules in (("mae", ("ref_mae", "nref_mae")), ("hold", ("ref_hold", "nref_hold"))):
                cand = [f"veto:{fam}_{H}:{q}" for H in (5, 8, 13, 24) if f"veto:{fam}_{H}:{q}" in dc.index]
                if cand:
                    b = dc.loc[cand].sort_values("S_IS", ascending=False).iloc[0]
                    r[f"лучший {fam} (H)"] = f"{b.name.split(':')[1]}: {b['S_IS']:+.0f} / {b['PFmin']:.2f}"
                for rr in rules:
                    k = f"veto:{rr}:{q}"
                    if k in dc.index:
                        r[rr] = f"{dc.loc[k, 'S_IS']:+.0f} / {dc.loc[k, 'PFmin']:.2f}"
            for rr in ("ref_volrank", "nref_volrank"):
                k = f"veto:{rr}:{q}"
                if k in dc.index:
                    r[rr] = f"{dc.loc[k, 'S_IS']:+.0f} / {dc.loc[k, 'PFmin']:.2f}"
            tab.append(r)
    out.append("\n## 3. Правило вместо модели при той же квантили q (Σ IS / мин. PF; модель взята лучшая по H)\n")
    out.append(md(pd.DataFrame(tab)))
    text = "\n".join(out)
    open(os.path.join(OUT_DIR, f"{a.prefix}_tables.md"), "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
