"""
Grid 1h / 2h / 4h, часть 6, блок B (бриф `agent/factory/briefs/Grid_1h4h_P6_2026-10.md` §2.2 B1–B4): компактная таблица «опора × порог × знак × окно» — строка на узел (обе стороны):
PF мин 2022–2025 (лонг / шорт), PF лет выше опоры, USDT/год (% опоры), K2′, ось 10 / 26, 2026; вклад ног 2–3 за 2022–2025 у «разрешённых» и «запрещённых / изменённых» сделок
(`gd_legs.py`); отметка B4-предварительная: PF мин выше опоры И деньги ≥ 90 % опоры (без контроля — он в ступени 2).
    python analytics/runs/grid_range/gd_bsum.py --report out/d_b/report_F1.csv --legs out/d_b/legs_d_b1.csv --ref 0 --nodes 0-23 --out out/d_b/bsum_F1
"""
from __future__ import annotations

import argparse
import json
import os
from typing import List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
Y = (2022, 2023, 2024, 2025)


def f2(x: float) -> str:
    return "—" if x is None or not np.isfinite(x) else (f"{x:.2f}" if abs(x) < 100 else "∞")


def pf(s_pos: float, s_neg: float) -> float:
    return s_pos / s_neg if s_neg > 0 else np.nan


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", required=True)
    ap.add_argument("--legs", required=True)
    ap.add_argument("--ref", type=int, required=True)
    ap.add_argument("--nodes", required=True, help="a-b")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    r = pd.read_csv(os.path.join(BASE, a.report))
    lg = pd.read_csv(os.path.join(BASE, a.legs))
    lo, hi = (int(x) for x in a.nodes.split("-"))
    ref = r[(r["node"] == a.ref)].set_index("side")
    L: List[str] = ["| узел | PF 22 / 23 / 24 / 25 | мин (лонг / шорт) | лет PF > опоры | USDT/год (%) | K2′ | ось 10 / 26 | 2026 | ноги 2–3 разреш.: N · Σ | запрещ.: N · Σ | эффект Σ | B4-пред. |",
                    "|---|---|---|---:|---|---:|---|---:|---|---|---:|---|"]
    rows = []
    for k in range(lo, hi + 1):
        x = r[(r["node"] == k) & (r["side"] == "both")]
        if x.empty:
            continue
        x = x.iloc[0]
        xl = r[(r["node"] == k) & (r["side"] == "long")].iloc[0]
        xs = r[(r["node"] == k) & (r["side"] == "short")].iloc[0]
        rb = ref.loc["both"]
        above = sum(1 for y in Y if np.isfinite(x[f"PF{y}_36"]) and x[f"PF{y}_36"] > rb[f"PF{y}_36"])
        rel = x["usd_y_36"] / rb["usd_y_36"] if rb["usd_y_36"] else np.nan
        g = lg[(lg["node"] == k) & (lg["side"] == "обе") & (lg["year"].isin(Y))]
        if len(g):
            ok_line = f"{int(g['n_ok'].sum())} · {g['s_ok'].sum():+.0f}"
            bad_line = f"{int(g['n_bad'].sum())} · {g['s_bad'].sum():+.0f}"
            eff = g["eff"].sum()
        else:
            ok_line, bad_line, eff = "—", "—", np.nan
        pre = (x["PFmin_36"] > rb["PFmin_36"]) and rel >= 0.9 and k != a.ref
        lab = str(x["label"]).split("·", 1)[-1].strip()[:62]
        L.append(f"| {k} {lab} | " + " / ".join(f2(x[f"PF{y}_36"]) for y in Y) + f" | {f2(x['PFmin_36'])} ({f2(xl['PFmin_36'])} / {f2(xs['PFmin_36'])}) | {above} | "
                 f"{x['usd_y_36']:+.0f} ({rel:.0%}) | {x['ret_K2e_36']:.1f} % | {x.get('axis_10', '—')} / {x.get('axis_26', '—')} | {x['S2026_36']:+.0f} | {ok_line} | {bad_line} | "
                 f"{eff:+.0f} | {'✓' if pre else ''} |")
        rows.append({"node": k, "label": x["label"], "pfmin": x["PFmin_36"], "above": above, "rel": rel, "k2e": x["ret_K2e_36"], "pre": pre})
    txt = "\n".join(L) + "\n"
    open(os.path.join(BASE, a.out + ".md"), "w").write(txt)
    pd.DataFrame(rows).to_csv(os.path.join(BASE, a.out + ".csv"), index=False)
    print(txt)


if __name__ == "__main__":
    main()
