"""
Grid 1h / 4h, часть 4 (бриф `agent/factory/briefs/Grid_1h4h_P4_2026-10.md` §3, правило оси «плацебо выше p95 в ≥ 3 годах»): разбор розыгрышей плацебо стенда `gs_stand.py`
(out/<тег>/placebo.feather: node, draw, year, side, pnl — виды state / pat / combo / mfilt / pfa) против реальных сделок узла (trades.feather).
По узлу × стороне (обе / лонг / шорт) × году IS: PF и Σ факта, p50 / p95 розыгрышей, перцентиль факта; «лет выше p95» по PF и по Σ.
    python analytics/runs/grid_range/gs_plc.py --runs s_2p --out out/s_2/placebo --title "…"
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2022, 2023, 2024, 2025]


def pf_g(gp: np.ndarray, gl: np.ndarray) -> np.ndarray:
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(gl > 0, gp / np.where(gl > 0, gl, 1.0), np.where(gp > 0, np.inf, np.nan))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="")
    a = ap.parse_args()
    rows: List[Dict] = []
    L = [f"# {a.title or a.out}", "", "Факт против розыгрышей плацебо (вид плацебо — в подписи прогона); PF / Σ по годам IS; «выше p95» — факт строго выше 95-го перцентиля розыгрышей.", "",
         "| узел | сторона | розыгр. | PF факт 22 / 23 / 24 / 25 | PF p95 плацебо | перцентиль PF | лет PF > p95 | Σ факт / p95 по годам | лет Σ > p95 |",
         "|---|---|---:|---|---|---|---:|---|---:|"]
    for run in a.runs:
        t = pd.read_feather(os.path.join(BASE, "out", run, "trades.feather"))
        pl = pd.read_feather(os.path.join(BASE, "out", run, "placebo.feather"))
        tags_p = os.path.join(BASE, f"nodes_{run}_tags.json")
        tags = json.load(open(tags_p)) if os.path.exists(tags_p) else []
        draws = int(pl["draw"].max()) + 1
        for k in sorted(pl["node"].unique()):
            for sname, sv in (("обе", None), ("лонг", 1), ("шорт", -1)):
                tk = t[(t["node"] == k) & t["year"].isin(YEARS)]
                pk = pl[(pl["node"] == k) & pl["year"].isin(YEARS)]
                if sv is not None:
                    tk, pk = tk[tk["side"] == sv], pk[pk["side"] == sv]
                if len(tk) < 20:
                    continue
                r = {"run": run, "node": int(k), "side": sname, "draws": draws}
                pf_cells, p95_cells, pct_cells, s_cells = [], [], [], []
                n_pf = n_s = 0
                for y in YEARS:
                    ty = tk[tk["year"] == y]["pnl"]
                    gp_r, gl_r = float(ty[ty > 0].sum()), float(-ty[ty < 0].sum())
                    pf_r = gp_r / gl_r if gl_r > 0 else (np.inf if gp_r > 0 else np.nan)
                    py = pk[pk["year"] == y]
                    g = py.assign(gp=py["pnl"].clip(lower=0), gl=(-py["pnl"]).clip(lower=0)).groupby("draw")[["gp", "gl", "pnl"]].sum().reindex(range(draws), fill_value=0.0)
                    pfd = pf_g(g["gp"].values, g["gl"].values)
                    pfd = np.where(np.isfinite(pfd), pfd, np.nan)
                    p95 = float(np.nanpercentile(pfd, 95)) if np.isfinite(pfd).any() else np.nan
                    pct = float(np.nanmean(pfd < pf_r)) * 100 if np.isfinite(pfd).any() else np.nan
                    s95 = float(np.percentile(g["pnl"].values, 95))
                    n_pf += int(np.isfinite(p95) and pf_r > p95)
                    n_s += int(float(ty.sum()) > s95)
                    pf_cells.append(f"{pf_r:.2f}")
                    p95_cells.append(f"{p95:.2f}")
                    pct_cells.append(f"{pct:.0f}")
                    s_cells.append(f"{ty.sum():+.0f} / {s95:+.0f}")
                    r.update({f"PF{y}": pf_r, f"p95_{y}": p95, f"pct_{y}": pct, f"S{y}": float(ty.sum()), f"s95_{y}": s95})
                r.update({"years_pf_above": n_pf, "years_s_above": n_s})
                rows.append(r)
                lab = tags[k] if k < len(tags) else ""
                L.append(f"| {run}#{k} {lab[:70]} | {sname} | {draws} | {' / '.join(pf_cells)} | {' / '.join(p95_cells)} | {' / '.join(pct_cells)} | {n_pf} | "
                         f"{' · '.join(s_cells)} | {n_s} |")
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    pd.DataFrame(rows).to_csv(os.path.join(BASE, a.out + ".csv"), index=False)
    with open(os.path.join(BASE, a.out + ".md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"готово: {a.out}.md ({len(rows)} строк)")


if __name__ == "__main__":
    main()
