#!/usr/bin/env python3
"""
Трек ZEC 2h: единый ранжир кандидатов батчей `zvt` (MAE-голова: соло и сочетания на одном горизонте)
и `zd` (блок D — схема Ишимоку: две головы, разные горизонты, два порога). 21.09.2026, запрос пользователя
«отбери 10–15 лучших по профиту / профит-фактору / устойчивости по годам».

Оба батча посчитаны в ОДНОЙ ячейке (ZEC, ema 5/20, стоп 3.0 / тейк 6.0 ATR, выход 36 баров, масштаб 1,
WARMUP 6, detail 1h, сид 42) и с одним контролем-базой `z1_zec_e520_s3_h36_zvt` → сопоставимы напрямую.

Ранг = среднее нормированных рангов по четырём осям (каждая ось: 0 = худший конфиг выборки, 1 = лучший):
  профит      — Σ USDT 2022–2025;
  устойчивость— минимальный годовой PF (худший год);
  PF в среднем— средний годовой PF 2022–2025;
  неслучайность — перцентиль Σ IS среди 1000 случайных отсевов той же доли сделок базы (плацебо).
Показываются также число IS-лет с PF ≥ 1.15 (гейт ветки), сделок в год и 2026 (вне отбора).

ЗАПУСК (VPS-2, docker): python _m2h_zec_rank.py [--top 15] [--min-placebo 0]
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

REPORTS = Path("/freqtrade/analytics/runs/m2h/batch_reports")
BATCHES = ("zvt", "zd")
IS = ("2022", "2023", "2024", "2025")
CONTROLS = {"zvt_none", "z1_zec_e520_s3_h36_zvt"}


def cell(v: str) -> tuple[float, float, int]:
    """Ячейка отчёта «+291/1.60/72» → (Σ USDT, PF, сделок)."""
    if not isinstance(v, str) or v.strip() in ("", "—"):
        return float("nan"), float("nan"), 0
    s, p, n = v.split("/")
    return float(s), float(p), int(n)


def norm(s: pd.Series) -> pd.Series:
    """Нормировка в [0, 1]: 0 — худшее значение выборки, 1 — лучшее."""
    lo, hi = s.min(), s.max()
    return (s - lo) / (hi - lo) if hi > lo else pd.Series(0.5, index=s.index)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=15)
    ap.add_argument("--min-placebo", type=float, default=0.0, help="отсечь конфиги ниже этого перцентиля плацебо")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/batch_reports/zec_rank.csv")
    a = ap.parse_args()

    rows = []
    for b in BATCHES:
        rep = pd.read_csv(REPORTS / f"{b}_report.csv")
        plc = pd.read_csv(REPORTS / f"placebo_drop_{b}.csv").set_index("cfg")["перцентиль ml"]
        for _, r in rep.iterrows():
            if r["cfg"] in CONTROLS or int(r["is_years"]) != 4:
                continue
            years = {y: cell(r[y]) for y in IS}
            pfs = [v[1] for v in years.values()]
            s26, p26, n26 = cell(r.get("2026", "—"))
            rows.append({"cfg": r["cfg"], "батч": b, "Σ IS": round(float(r["usdt_is"])),
                         "PF мин": round(min(pfs), 2), "PF ср": round(sum(pfs) / len(pfs), 2),
                         "лет PF≥1.15": int(r["years_ge_gate"]), "сделок/год": int(r["n_year"]),
                         "плацебо": float(plc.get(r["cfg"], float("nan"))),
                         "2026 Σ": round(s26), "2026 PF": p26,
                         **{f"г{y}": r[y] for y in IS}})
    df = pd.DataFrame(rows)
    base = pd.read_csv(REPORTS / "zvt_report.csv").set_index("cfg").loc["zvt_none"]
    df = df[df["плацебо"] >= a.min_placebo].copy()
    df["ранг"] = ((norm(df["Σ IS"]) + norm(df["PF мин"]) + norm(df["PF ср"]) + norm(df["плацебо"])) / 4).round(3)
    df = df.sort_values("ранг", ascending=False).reset_index(drop=True)
    df.insert(0, "№", df.index + 1)
    df.to_csv(a.out, index=False)
    cols = ["№", "cfg", "батч", "Σ IS", "PF мин", "PF ср", "лет PF≥1.15", "сделок/год", "плацебо",
            "2026 Σ", "2026 PF", "ранг"] + [f"г{y}" for y in IS]
    with pd.option_context("display.width", 300, "display.max_columns", 30):
        print(f"=== кандидаты ZEC 2h: {len(df)} конфигов (zvt + zd), база Σ IS {base['usdt_is']:.0f} / "
              f"PF мин {base['pf_min']} / {int(base['n_year'])} сделок в год ===")
        print(df.head(a.top)[cols].to_string(index=False))
    print(f"\nCSV: {a.out}")


if __name__ == "__main__":
    main()
