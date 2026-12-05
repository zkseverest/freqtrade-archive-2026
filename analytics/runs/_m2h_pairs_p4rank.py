#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs, фаза 4b — ранг комбо `pp4b` внутри пары и выбор топ-4 на сиды 44 / 46 (директор, 02.10.2026).

Ранг — формула ZEC (`_m2h_zec_rank.py`): среднее min-max-нормировок четырёх величин внутри пары, но вместо Σ IS в USDT — доход на
вложенный капитал `ret_IS` (журнал §2: все сравнения — доход на капитал; сайзинг меняет Σ USDT при том же наборе сделок):
  rank_ret = mean(norm(ret_IS), norm(PF_min), norm(PF_avg), norm(placebo_pct)); при равенстве — доход худшего IS-года.
Рядом — носитель комбо (строка фазы 3) и скрин критериев на сиде 42 (справочно, приёмка — на трёх сидах):
  К1 — PF ≥ 1.15 в каждом IS-году; К2 (сид 42) — ×база ≥ 2, PF мин ≥ PF мин базы, 2026 ≥ 0.
Запуск (docker VPS-2, PYTHONPATH=/freqtrade/analytics/runs): python _m2h_pairs_p4rank.py [--eval p4/pp4b_eval.csv] [--top 4] [--seeds-out p4/seeds_pp4b.json]
"""
from __future__ import annotations

import argparse
import json
import re

import numpy as np
import pandas as pd

from _m2h_pairs_gen import OUT

IS = ("2022", "2023", "2024", "2025")
P3 = ["p3/pp3_eval.csv", "p3/pp3x_eval.csv", "p3/pp3b_eval.csv", "p3/pp3c_eval.csv"]


def norm(x: pd.Series) -> pd.Series:
    lo, hi = x.min(), x.max()
    return (x - lo) / (hi - lo) if hi > lo else x * 0 + 0.5


def worst_year(r: pd.Series) -> float:
    v = [r.get(f"ret{y}") for y in IS]
    v = [x for x in v if pd.notna(x)]
    return min(v) if v else np.nan


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--eval", default="p4/pp4b_eval.csv")
    ap.add_argument("--top", type=int, default=4)
    ap.add_argument("--seeds-out", default="")
    a = ap.parse_args()
    ev = pd.read_csv(OUT / a.eval)
    plan = json.loads((OUT / "p4" / "plan.json").read_text())
    p3 = pd.concat([pd.read_csv(OUT / f) for f in P3 if (OUT / f).exists()], ignore_index=True).drop_duplicates("cfg", keep="last")
    p3 = p3.set_index("cfg")
    seeds = []
    for pair, g in ev.groupby("pair"):
        g = g.copy()
        g["rank_ret"] = ((norm(g["ret_IS"]) + norm(g["PF_min"]) + norm(g["PF_avg"]) + norm(g["placebo_pct"].fillna(50))) / 4).round(3)
        g["worst"] = g.apply(worst_year, axis=1)
        g["K1"] = g.apply(lambda r: all(pd.notna(r.get(f"PF{y}")) and r[f"PF{y}"] >= 1.15 for y in IS), axis=1)
        g["K2s42"] = (g["x_base"] >= 2) & (g["PF_min"] >= g["base_PF_min"]) & (g["S2026"] >= 0)
        g = g.sort_values(["rank_ret", "worst"], ascending=False)
        print(f"\n=== {pair}: {len(g)} комбо; доход % / PF мин / PF ср / N / DD ст / плацебо / ×база / 2026 Σ·PF·N / К1 / К2(с42) / ранг ===")
        for role in ("A", "B"):
            src = plan.get(pair, {}).get(role, {}).get("src")
            if src and src in p3.index:
                c = p3.loc[src]
                print(f"  носитель {role} {src}: {c['ret_IS']:.2f} / {c['PF_min']:.2f} / {c['PF_avg']:.2f} / {c['N_yr']:.0f} / {c['DD_st']:.2f}"
                      f" / {c['placebo_pct']:.1f} / ×{c['x_base']:.2f} / {c['2026']}")
        for i, (_, r) in enumerate(g.iterrows()):
            mark = "★" if i < a.top else " "
            yrs = " | ".join(str(r[y]) for y in IS)
            print(f" {mark} {r['cfg']}: {r['ret_IS']:.2f} / {r['PF_min']:.2f} / {r['PF_avg']:.2f} / {r['N_yr']:.0f} / {r['DD_st']:.2f}"
                  f" / {r['placebo_pct']:.1f} / ×{r['x_base']:.2f} / {r['2026']} / {'✓' if r['K1'] else '✗'} / {'✓' if r['K2s42'] else '✗'}"
                  f" / {r['rank_ret']:.3f}   [{yrs}]")
            if i < a.top:
                seeds.append(r["cfg"])
    if a.seeds_out:
        (OUT / a.seeds_out).write_text(json.dumps(seeds, ensure_ascii=False, indent=1) + "\n")
        print(f"\nтоп-{a.top} → {a.seeds_out}: {len(seeds)} конфигов")


if __name__ == "__main__":
    main()
