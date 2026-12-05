#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs §8 — таблицы финального отчёта эшелона: по каждой паре «вариант × год» (директор, 02.10.2026).

Строки пары: база каркаса «чемпион» (= чемпион фабрики v2b, `p1/pp1_table.csv`) и «быстрого» каркаса; носители A / B фазы 4 (сид 42 + свод трёх сидов
`p3/pp3d_seeds.csv`); топ-4 комбо пары (`p4/pp4b_eval.csv` + `p4/pp4s_seeds.csv`); объекты фазы 5 — hold-out и база с теми же слоями (`p5/pp5_eval.csv`);
К2-кандидат фазы 3 (NEAR). Колонки: годы 2022–2026 (Σ / PF / N, сид 42), доход на капитал IS %, PF мин, просадка в ср. стейках, N в год, плацебо, ×база,
сиды (доход медиана / худший), К1 / К2 / К3 на трёх сидах.
Запуск (docker VPS-2, PYTHONPATH=/freqtrade/analytics/runs): python _m2h_pairs_tier_tables.py --out tier1_tables.md
"""
from __future__ import annotations

import argparse
import json

import pandas as pd

from _m2h_pairs_gen import OUT, base_name, load_frames

YRS = ("2022", "2023", "2024", "2025", "2026")
SRC = ["p3/pp3_eval.csv", "p3/pp3x_eval.csv", "p3/pp3b_eval.csv", "p3/pp3c_eval.csv", "p4/pp4b_eval.csv", "p5/pp5_eval.csv"]
SEEDS = ["p3/pp3d_seeds.csv", "p4/pp4s_seeds.csv"]
EXTRA = {"NEAR": ["pp3c_pp3b_near_ch_E_sc12_l0.5_c70_vs67"]}          # К2-кандидат фазы 3


def f2(x) -> str:
    return "—" if pd.isna(x) else f"{x:.2f}"


def ck(x) -> str:
    return "" if pd.isna(x) else ("✓" if bool(x) else "·")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="tier1_tables.md")
    a = ap.parse_args()
    P1 = pd.read_csv(OUT / "p1/pp1_table.csv").set_index("cfg")
    U = pd.concat([pd.read_csv(OUT / f) for f in SRC if (OUT / f).exists()], ignore_index=True).drop_duplicates("cfg", keep="last").set_index("cfg")
    S = pd.concat([pd.read_csv(OUT / f) for f in SEEDS if (OUT / f).exists()], ignore_index=True).drop_duplicates("src", keep="last").set_index("src")
    plan = json.loads((OUT / "p4/plan.json").read_text())
    p5 = json.loads((OUT / "p5/plan.json").read_text())
    frames = load_frames()
    top = [c for c in plan.get("seeds", [])]
    hdr = ("| Вариант | Конфиг | 2022 | 2023 | 2024 | 2025 | 2026 | Доход IS % | PF мин | DD ст | N/год | Плацебо | ×база | Сиды: доход мед / худший | К1 К2 К3 |\n"
           "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
    out = ["# MACross-2H пары — эшелон 1: таблицы «вариант × год» (финальный отчёт, бриф §8)", "",
           "> Сгенерировано `analytics/runs/_m2h_pairs_tier_tables.py` 02.10.2026 из оценок VPS-2 (`analytics/runs/m2h/pairs/`). Годы — Σ USDT / PF / N сделок, сид 42;",
           "> доход — 100 · Σ IS / Σ стейков; DD — просадка в средних стейках; сиды — доход на капитал по сидам 42 / 44 / 46 (медиана / худший); К1–К3 — журнал §2 на трёх сидах.",
           "> Журнал ветки — `MACross_2h_Pairs_Research.md` (§9 история, Т1–Т12).", ""]
    for p in ("IOTA", "HBAR", "BCH", "DOT", "NEAR", "BAND"):
        out += [f"## {p}", "", hdr]
        fr = frames.get(p, {})
        for key, lab in (("ch", "база «чемпион» (v2b)"), ("fa", "база «быстрый»")):
            if key in fr:
                bn = base_name(p, fr[key])
                if bn in P1.index:
                    r = P1.loc[bn]
                    out.append(f"| {lab} | `{bn}` | " + " | ".join(str(r[y]) for y in YRS) +
                               f" | {f2(r['ret_cap_pct'])} | {f2(r['PF_min'])} | {f2(r['DD_st'])} | {r['N_yr']:.0f} | — | 1.00 | — | |")
        rows = [(f"носитель {role}", plan[p][role]["src"]) for role in ("A", "B") if role in plan.get(p, {})]
        rows += [("К2-кандидат фазы 3", c) for c in EXTRA.get(p, [])]
        rows += [("комбо топ-4", c) for c in top if c.startswith(f"pp4b_{p.lower()}_")]
        for c in p5.get("holdout", []):
            if c in U.index and U.loc[c, "pair"] == p:
                rows += [("hold-out (наборы 2022–2024)", f"pp5h_{c}"), ("база с теми же слоями", f"pp5b_{c}")]
        for lab, c in rows:
            if c not in U.index:
                out.append(f"| {lab} | `{c}` | нет оценки | | | | | | | | | | | | |")
                continue
            r = U.loc[c]
            sd = S.loc[c] if c in S.index else None
            seeds = f"{f2(sd['ret_IS_med'])} / {f2(sd['ret_IS_min'])}" if sd is not None else "—"
            kk = f"{ck(sd['K1'])} {ck(sd['K2'])} {ck(sd['K3'])}" if sd is not None else ""
            out.append(f"| {lab} | `{c}` | " + " | ".join(str(r[y]) for y in YRS) +
                       f" | {f2(r['ret_IS'])} | {f2(r['PF_min'])} | {f2(r['DD_st'])} | {r['N_yr']:.0f} | {r['placebo_pct']:.1f} | {f2(r['x_base'])} | {seeds} | {kk} |")
        out.append("")
    (OUT / a.out).write_text("\n".join(out) + "\n")
    print(f"записано {OUT / a.out}: {len(out)} строк")


if __name__ == "__main__":
    main()
