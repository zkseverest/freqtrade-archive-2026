"""
Grid 1h / 4h, часть 5, блок H, шаг H0 (бриф §2.3): распределения признаков шорт-сделок носителей 4h (out/<тег>/trades.feather с колонками GRID_P4_COLS) — квантили GK-волатильности
(gk30 / gk8) по сделкам шорта IS 2022–2025 для порогов оси (1) {q70, q80, q90}; справочно — доли шортов по знаку недели, по ходу BTC за 24 ч, по фандингу, по растянутости.
    bash runs/grid_1h4h_p5/run_py.sh analytics/runs/grid_range/gc_h0q.py --run c_5h --out out/c_5/quantiles.json
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"


def pf(x: np.ndarray) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else float("inf")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    t = pd.read_feather(os.path.join(BASE, "out", a.run, "trades.feather"))
    res = {}
    for k in sorted(t["node"].unique()):
        s = t[(t["node"] == k) & (t["side"] == -1) & t["year"].between(2022, 2025)]
        r = {"N_short_IS": int(len(s))}
        for c in ("gk30", "gk8"):
            x = s[c].dropna().values
            r[c] = {f"q{q}": float(np.quantile(x, q / 100)) for q in (50, 70, 80, 90)}
        r["wk_dir"] = {str(v): {"N": int((s["wk_dir"] == v).sum()), "PF": pf(s.loc[s["wk_dir"] == v, "pnl"].values)} for v in (-1.0, 1.0)}
        for thr in (-1.0, -0.5, 0.5, 1.0):
            m = (s["btc24"] <= thr) if thr < 0 else (s["btc24"] >= thr)
            r[f"btc24_{thr:+.1f}"] = {"N": int(m.sum()), "PF": pf(s.loc[m, "pnl"].values)}
        for thr in (0.0, 0.0001):
            m = s["fund_rate"] >= thr
            r[f"fund_ge_{thr}"] = {"N": int(m.sum()), "PF": pf(s.loc[m, "pnl"].values)}
        for y in (2022, 2023, 2024, 2025):
            r[f"PF{y}"] = pf(s.loc[s["year"] == y, "pnl"].values)
        res[int(k)] = r
        print(f"узел {k}: шортов IS {r['N_short_IS']}, gk30 q70/80/90 {r['gk30']['q70']:.4f} / {r['gk30']['q80']:.4f} / {r['gk30']['q90']:.4f}, "
              f"gk8 {r['gk8']['q70']:.4f} / {r['gk8']['q80']:.4f} / {r['gk8']['q90']:.4f}; PF шорта по годам "
              + " / ".join(f"{r[f'PF{y}']:.2f}" for y in (2022, 2023, 2024, 2025)), flush=True)
    od = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(od), exist_ok=True)
    json.dump(res, open(od, "w"), ensure_ascii=False, indent=1)
    print(f"готово → {od}")


if __name__ == "__main__":
    main()
