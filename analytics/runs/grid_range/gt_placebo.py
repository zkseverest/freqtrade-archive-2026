"""
Grid TF (фабрика Grid_TF_Compare, блок 3): разбор плацебо стенда (--placebo N --placebo-kind state | confirm) — настоящий узел против розыгрышей
случайных флагов той же доли (режим «цена в области стоимости» / подтверждение пин-баром) по годам IS.
Правило брифа §3: настоящий PF выше p95 случайного в ≥ 3 годах из 4; хуже случайного (ниже p50 в ≥ 3 годах) — признак дефекта стенда → стоп и разбор.
    python analytics/runs/grid_range/gt_placebo.py --runs t_7s_1 t_7c_2 --out out/t_7/placebo [--pairs ...]
"""
from __future__ import annotations

import argparse
import json
import os
from typing import List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
PAIRS = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
YEARS = [2022, 2023, 2024, 2025]


def pf(x: np.ndarray) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else (float("inf") if g > 0 else float("nan"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pairs", nargs="*", default=PAIRS)
    a = ap.parse_args()
    L = ["| прогон | узел | вид | PF 22 / 23 / 24 / 25 (факт) | p50 случайных | p95 случайных | лет выше p95 | лет ниже p50 | Σ факт / p50 / p95 | перцентиль Σ | вердикт |",
         "|---|---|---|---|---|---|---:|---:|---|---:|---|"]
    rows = []
    for tag in a.runs:
        d = os.path.join(BASE, "out", tag)
        pl = pd.read_feather(os.path.join(d, "placebo.feather"))
        tr = pd.read_feather(os.path.join(d, "trades.feather"))
        tr = tr[tr["pair"].isin(a.pairs) & tr["year"].isin(YEARS)]
        tpath = os.path.join(BASE, f"nodes_{tag}_tags.json")
        tags = json.load(open(tpath)) if os.path.exists(tpath) else []
        kind = "подтверждение" if "_c" in tag.split("t_", 1)[-1][:4] or tag.startswith("t_7c") else "режим"   # тег t_7c_* — плацебо подтверждения
        for k in sorted(pl["node"].unique()):
            real = tr[tr["node"] == k]
            p = pl[(pl["node"] == k) & pl["year"].isin(YEARS)]
            draws = sorted(p["draw"].unique())
            pf_real = [pf(real[real["year"] == y]["pnl"].values) for y in YEARS]
            p50, p95, above, below = [], [], 0, 0
            for i, y in enumerate(YEARS):
                py = p[p["year"] == y]
                vals = np.array([pf(py[py["draw"] == dr]["pnl"].values) for dr in draws], dtype=float)
                vals = np.where(np.isnan(vals), 0.0, vals)
                q50, q95 = float(np.quantile(vals, 0.5)), float(np.quantile(vals, 0.95))
                p50.append(q50)
                p95.append(q95)
                above += int(pf_real[i] > q95)
                below += int(pf_real[i] < q50)
            sums = p.groupby("draw")["pnl"].sum().reindex(draws, fill_value=0.0).values
            s_real = float(real["pnl"].sum())
            pct = float((sums < s_real).mean() * 100)
            verdict = "✓ выше p95 в ≥ 3 из 4" if above >= 3 else ("⚠️ хуже случайного — разбор" if below >= 3 else "✗")
            lab = tags[k].split(" — ")[0] if k < len(tags) else f"#{k}"
            f = lambda v: "/".join(f"{x:.2f}" if np.isfinite(x) else "∞" for x in v)
            L.append(f"| {tag} | {lab} | {kind} | {f(pf_real)} | {f(p50)} | {f(p95)} | {above} | {below} | {s_real:+.0f} / {np.quantile(sums, 0.5):+.0f} / "
                     f"{np.quantile(sums, 0.95):+.0f} | {pct:.0f} | {verdict} |")
            rows.append({"run": tag, "node": k, "label": lab, "kind": kind, "above": above, "below": below, "pct_sum": pct})
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out + ".md", "w").write("\n".join(L) + "\n")
    pd.DataFrame(rows).to_csv(out + ".csv", index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
