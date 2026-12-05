"""
Grid 1h / 4h, часть 1, блок M4 (бриф §2.6): разбор плацебо ML стенда (`--placebo N --placebo-kind ml [--placebo-dd]` — случайное вето той же доли по паре и году,
блоки — сутки; стенд пишет out/<tag>/placebo_ml.csv и placebo_dd.csv). По узлу: PF по годам IS (факт) против p50 / p95 розыгрышей, лет выше p95 / ниже p50,
Σ IS факт / p50 / p95 и перцентиль. Правило брифа §3: факт выше p95 в ≥ 3 годах из 4; ниже p50 в ≥ 3 годах — хуже случайного → дефект стенда, стоп и разбор.
    python analytics/runs/grid_range/gh_placebo.py --runs h_13_4h_pl_k6v h_13_1h_pl_k6t --out out/h_13/placebo
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List

import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2022, 2023, 2024, 2025]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    L = ["| прогон | узел (гейт) | PF 22 / 23 / 24 / 25 факт | p50 случайных | p95 случайных | лет выше p95 | лет ниже p50 | Σ IS факт / p50 / p95 | перцентиль Σ | MaxDD факт / p50 | вердикт |",
         "|---|---|---|---|---|---:|---:|---|---:|---|---|"]
    rows: List[Dict] = []
    for tag in a.runs:
        d = os.path.join(BASE, "out", tag)
        p = pd.read_csv(os.path.join(d, "placebo_ml.csv"))
        p["period"] = p["period"].astype(str)
        dd = pd.read_csv(os.path.join(d, "placebo_dd.csv")) if os.path.exists(os.path.join(d, "placebo_dd.csv")) else None
        tpath = os.path.join(BASE, f"nodes_{tag}_tags.json")
        tags = json.load(open(tpath)) if os.path.exists(tpath) else []
        for k, g in p.groupby("node"):
            gy = g.set_index("period")
            real = [float(gy.loc[str(y), "pf_real"]) if str(y) in gy.index else float("nan") for y in YEARS]
            q50 = [float(gy.loc[str(y), "pf_p50"]) if str(y) in gy.index else float("nan") for y in YEARS]
            q95 = [float(gy.loc[str(y), "pf_p95"]) if str(y) in gy.index else float("nan") for y in YEARS]
            above = sum(r > q for r, q in zip(real, q95))
            below = sum(r < q for r, q in zip(real, q50))
            s = gy.loc["IS"] if "IS" in gy.index else None
            ddc = ""
            if dd is not None and "node" in dd.columns:
                x = dd[dd["node"] == k]
                if len(x):
                    x = x.iloc[0]
                    ddc = f"{x.get('dd_real', float('nan')):.0f} / {x.get('dd_p50', float('nan')):.0f}"
            verdict = "✓ выше p95 в ≥ 3 из 4" if above >= 3 else ("⚠️ хуже случайного — разбор" if below >= 3 else "✗")
            lab = tags[k].split(" — ")[0] if k < len(tags) else str(g["ml"].iloc[0])
            f = lambda v: " / ".join(f"{x:.2f}" for x in v)  # noqa: E731
            scell = f"{s['sum_real']:+.0f} / {s['sum_p50']:+.0f} / {s['sum_p95']:+.0f}" if s is not None else ""
            pct = f"{100 * s['sum_rank']:.0f}" if s is not None else ""
            L.append(f"| {tag} | {lab} | {f(real)} | {f(q50)} | {f(q95)} | {above} | {below} | {scell} | {pct} | {ddc} | {verdict} |")
            rows.append({"run": tag, "node": int(k), "label": lab, "above": above, "below": below, "sum_rank": s["sum_rank"] if s is not None else None})
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out + ".md", "w").write("\n".join(L) + "\n")
    pd.DataFrame(rows).to_csv(out + ".csv", index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
