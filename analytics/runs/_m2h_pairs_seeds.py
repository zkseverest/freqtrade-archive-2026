#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs — свод по сидам 42 / 44 / 46 (фаза 3d) и выбор носителей фазы 4 (директор, 28.09.2026).

Источник (сид 42) — строка объединённых оценок `pp3` / `pp3x` / `pp3b` / `pp3c`; сиды 44 / 46 (при ансамбле K — 42 + K, 42 + 2K) — строки
`pp3d_<источник>_s<сид>` из `p3/pp3d_eval.csv`. По каждому источнику: медиана и худший сид (Σ IS, доход на капитал, PF по годам, PF мин,
PF ср, N в год, просадка в стейках, плацебо, 2026), критерии журнала §2:
  К1 — PF ≥ 1.15 в каждом IS-году на МЕДИАНЕ сидов;
  К2 — доход на капитал ХУДШЕГО сида ≥ 2 × базы; PF мин худшего сида ≥ PF мин базы; Σ 2026 ≥ 0 на ≥ 2 сидах из 3;
  К3 — плацебо (перцентиль Σ IS против случайного отсева той же доли) ≥ 95 на медиане сидов.
Носители (бриф §4, поправка v2 §10): на паре — лучший одноголовый (соло `pp3_*` / `pp3x_*`) и лучший двухголовый (D/E и их F/G) по рангу
формулы ZEC на медианах сидов (нормировки Σ IS, PF мин, PF ср, плацебо внутри пары); при равенстве — выше доход худшего сида.

Запуск (docker VPS-2, PYTHONPATH=/freqtrade/analytics/runs):
  python _m2h_pairs_seeds.py [--out p3/pp3d_seeds.csv]
"""
from __future__ import annotations

import argparse
import re

import numpy as np
import pandas as pd

from _m2h_pairs_gen import OUT

IS = ("2022", "2023", "2024", "2025")
EVALS = ["p3/pp3_eval.csv", "p3/pp3x_eval.csv", "p3/pp3b_eval.csv", "p3/pp3c_eval.csv"]
COLS = ["S_IS", "ret_IS", "PF_min", "PF_avg", "N_yr", "DD_st", "placebo_pct", "S2026", "PF2026", *[f"PF{y}" for y in IS]]


def norm(s: pd.Series) -> pd.Series:
    lo, hi = s.min(), s.max()
    return (s - lo) / (hi - lo) if hi > lo else s * 0 + 0.5


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds-eval", default="p3/pp3d_eval.csv")
    ap.add_argument("--out", default="p3/pp3d_seeds.csv")
    # 02.10.2026 (фаза 4s): источники сида 42 из других оценок (комбо `p4/pp4b_eval.csv`) и ранг по доходу на капитал вместо Σ IS
    # (журнал §2: сайзинг меняет Σ USDT при тех же сделках); по умолчанию — прежнее поведение фазы 3d
    ap.add_argument("--evals", default=",".join(EVALS))
    ap.add_argument("--rank-col", default="S_IS", choices=["S_IS", "ret_IS"])
    a = ap.parse_args()
    U = pd.concat([pd.read_csv(OUT / e) for e in a.evals.split(",")], ignore_index=True).drop_duplicates("cfg").set_index("cfg")
    D = pd.read_csv(OUT / a.seeds_eval)
    D["src"] = D["cfg"].str.replace(r"^pp3d_", "", regex=True).str.replace(r"_s\d+$", "", regex=True)
    D["seed"] = D["cfg"].str.extract(r"_s(\d+)$")[0].astype(int)
    rows = []
    for src, g in D.groupby("src", sort=False):
        if src not in U.index:
            continue
        s42 = U.loc[src]
        seeds = [s42] + [r for _, r in g.iterrows()]
        ok = [r for r in seeds if r["status"] == "ok"]
        rec = {"pair": s42["pair"], "src": src, "heads": "1" if src.startswith(("pp3_", "pp3x_")) else "2",
               "block": s42["block"], "n_seeds_ok": len(ok), "seeds": "42/" + "/".join(str(x) for x in sorted(g["seed"])),
               "base_ret_IS": s42["base_ret_IS"], "base_PF_min": s42["base_PF_min"]}
        if len(ok) < 3:
            rec["status"] = f"сидов ok {len(ok)} из 3"
            rows.append(rec)
            continue
        T = pd.DataFrame(ok)[COLS].astype(float)
        for c in COLS:
            rec[f"{c}_med"], rec[f"{c}_min"], rec[f"{c}_max"] = T[c].median(), T[c].min(), T[c].max()
        rec["ret_IS_s42"] = float(s42["ret_IS"])
        rec["K1"] = all(T[f"PF{y}"].median() >= 1.15 for y in IS)
        rec["K2"] = bool(T["ret_IS"].min() >= 2 * s42["base_ret_IS"] and T["PF_min"].min() >= s42["base_PF_min"]
                         and (T["S2026"] >= 0).sum() >= 2)
        rec["K3"] = bool(T["placebo_pct"].median() >= 95)
        rec["x_base_worst"] = T["ret_IS"].min() / s42["base_ret_IS"] if s42["base_ret_IS"] else np.nan
        rec["years_med"] = " | ".join(f"{T[f'PF{y}'].median():.2f}" for y in (*IS,)) + f" | 2026 {T['S2026'].median():+.0f}/{T['PF2026'].median():.2f}"
        rec["status"] = "ok"
        rows.append(rec)
    R = pd.DataFrame(rows)
    ok = R[R["status"] == "ok"].copy()
    ok["rank_seed"] = 0.0
    for p, g in ok.groupby("pair"):
        ok.loc[g.index, "rank_seed"] = (norm(g[f"{a.rank_col}_med"]) + norm(g["PF_min_med"]) + norm(g["PF_avg_med"])
                                        + norm(g["placebo_pct_med"])) / 4
    R = R.merge(ok[["src", "rank_seed"]], on="src", how="left")
    R.to_csv(OUT / a.out, index=False)
    print(f"источников {len(R)}; ok {len(ok)}; CSV {OUT / a.out}")
    print("\nпара · головы · источник | ранг | доход % мед / худший / s42 | ×база худший | PF мин мед / худший | PF ср мед | N/год мед | "
          "DD мед | плацебо мед | PF лет мед | К1 К2 К3")
    for p, g in R[R["status"] == "ok"].sort_values(["pair", "heads", "rank_seed"], ascending=[True, True, False]).groupby("pair", sort=True):
        for _, r in g.iterrows():
            print(f"{p} {r.heads} {r.src} | {r.rank_seed:.3f} | {r.ret_IS_med:.2f} / {r.ret_IS_min:.2f} / {r.ret_IS_s42:.2f} | {r.x_base_worst:.2f} | "
                  f"{r.PF_min_med:.2f} / {r.PF_min_min:.2f} | {r.PF_avg_med:.2f} | {r.N_yr_med:.0f} | {r.DD_st_med:.1f} | {r.placebo_pct_med:.1f} | "
                  f"{r.years_med} | {'✓' if r.K1 else '·'} {'✓' if r.K2 else '·'} {'✓' if r.K3 else '·'}")
    bad = R[R["status"] != "ok"]
    if len(bad):
        print("\nне все сиды ok: " + "; ".join(f"{r.src} ({r.status})" for r in bad.itertuples()))
    print("\nНосители (ранг на медианах сидов; при равенстве — доход худшего сида):")
    for p, g in R[R["status"] == "ok"].groupby("pair", sort=True):
        for h, lab in (("1", "A одноголовый"), ("2", "B двухголовый")):
            gg = g[g["heads"] == h].sort_values(["rank_seed", "ret_IS_min"], ascending=False)
            if len(gg):
                r = gg.iloc[0]
                print(f"{p} {lab}: {r.src} (ранг {r.rank_seed:.3f}; доход мед {r.ret_IS_med:.2f} / худший {r.ret_IS_min:.2f}; PF мин мед "
                      f"{r.PF_min_med:.2f}; К1 {'✓' if r.K1 else '✗'} К2 {'✓' if r.K2 else '✗'} К3 {'✓' if r.K3 else '✗'})")


if __name__ == "__main__":
    main()
