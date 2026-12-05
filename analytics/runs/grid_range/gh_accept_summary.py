"""Компактная сводка приёмки ML-узлов (выход `gh_ml_accept.py`, csv) для директора: по носителю — строка носителя, лучшее правило, узлы шагов 1–4,
лучшие по доходу на K2 среди «гейт M + против носителя», и по виду гейта (голова) — лучший узел и число прошедших гейт M / против носителя.
    python analytics/runs/grid_range/gh_accept_summary.py out/h_11/accept_4h.csv [--top 5]
"""
from __future__ import annotations

import argparse
import os
import re

import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"


def kind_of(ml: str) -> str:
    """Вид гейта: голова без порога (veto:mae_24:0.4 → veto:mae_24; И-узлы — «И»)."""
    if "+" in ml:
        return "И"
    m = re.fullmatch(r"(veto|seek|abs):([a-z_0-9]+):[-0-9.]+", ml)
    return f"{m.group(1)}:{m.group(2)}" if m else ml


def line(r: pd.Series) -> str:
    return (f"{r['ml']:<34} PF {r['PF']:<26} M{'✓' if r['gateM'] else '✗'} {r['usdt_y']:+6.0f}/г N {r['N_y']:4.0f} DD {r['DD']:5.0f} K2 {r['ret_K2']:5.1f}% "
            f"нос {int(r['beat_base'])}/4{'с' if r['stab_base'] else ''}{'✓' if r['ok_base'] else '✗'} прав {r['ok_rule']} плато {r['plateau']} "
            f"10:{r['pf10']} 26:{r['pf26']} 2026 {r['S2026']:+.0f}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("csv")
    ap.add_argument("--top", type=int, default=4)
    a = ap.parse_args()
    T = pd.read_csv(os.path.join(BASE, a.csv))
    T["kind"] = T["ml"].map(kind_of)
    for run, g in T.groupby("run", sort=False):
        b = g.iloc[0]
        print(f"=== {run}: носитель {b['base_usdt']:+.0f}/г PF {b['base_PF']}; лучшее правило {b['best_rule']}")
        rr = g[g["ml"] == b["best_rule"]]
        if len(rr):
            print("  правило: " + line(rr.iloc[0]))
        p = g[g["pass_1_4"]]
        for _, r in p.iterrows():
            print("  ✓1–4  " + line(r))
        c = g[g["gateM"] & g["ok_base"] & ~g["pass_1_4"]].sort_values("ret_K2", ascending=False).head(a.top)
        for _, r in c.iterrows():
            print("  M+нос " + line(r))
        k = g.groupby("kind").agg(n=("ml", "size"), m=("gateM", "sum"), ok=("ok_base", "sum"), best=("ret_K2", "max"))
        print("  виды: " + "; ".join(f"{i} {int(x.m)}/{int(x.ok)}/{int(x.n)} K2≤{x.best:.0f}" for i, x in k.iterrows()))


if __name__ == "__main__":
    main()
