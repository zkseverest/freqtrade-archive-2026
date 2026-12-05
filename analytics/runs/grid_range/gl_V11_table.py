"""
Grid-Range M, итерация 11 (решение пользователя 14.10): профиль результата по срезам волатильности (без ML) — есть ли «середина» лучше верха или зависимость монотонная.
Источники: `out/m1_V11/digest.csv` (срезы и полосы ранга ATR % за 365 д, vol_min / vol_max), `out/m1_V11A/digest.csv` (срезы ATR % по квантилям пула сигналов, pf100).

    bash runs/run_py.sh analytics/runs/grid_range/gl_V11_table.py
Выход: out/m1_V11_table.md
"""
from __future__ import annotations

import os
from typing import List

import numpy as np
import pandas as pd

OUT_DIR = os.environ.get("GL_OUT", "/home/dev/trade/analytics/runs/grid_range/out")
YRS = [2022, 2023, 2024, 2025]
REF = {"G": "G (ранг ≥ 0.5, пин-бар)", "GW": "GW (ранг ≥ 0.5)", "K6": "К6 (ранг ≥ 0.65)"}


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else str(v) for v in r.values) + " |")
    return "\n".join(lines)


def table(tag: str, title: str) -> List[str]:
    p = os.path.join(OUT_DIR, tag, "digest.csv")
    if not os.path.exists(p):
        return [f"\n## {title}\n", "нет данных"]
    d = pd.read_csv(p)
    rows = []
    for _, r in d.iterrows():
        lab = r["ml"]
        if lab == "none":
            lab = "опорный: " + REF[r["carrier"]] if tag == "m1_V11" else "без фильтра волатильности"
        elif lab == "base_dp":
            lab = "без фильтра, популяция предсказаний"
        else:
            parts = lab.split(":")
            lab = f"{parts[1]} [{parts[2].replace('-', ', ')}]"
        sd = r["S_IS"] / r["DD"] if r["DD"] > 0 else float("nan")
        rows.append({"каркас": r["carrier"], "срез": lab, "PF 2022 / 23 / 24 / 25": " / ".join(f"{r[f'PF{y}']:.2f}" for y in YRS), "мин": r["PFmin"],
                     "гейт M": "✓" if str(r["gateM"]) == "True" else "✗", "Σ IS": f"{r['S_IS']:+.0f}", "сделок/год": r["N_yr"], "DD": int(r["DD"]),
                     "Σ / DD": round(sd, 2), "доход %/год": r["roc"], "2026": f"{r['S2026']:+.0f}"})
    return [f"\n## {title}\n", md(pd.DataFrame(rows))]


def main() -> None:
    out = table("m1_V11", "1. Срезы ранга ATR % за 365 дней (vol_min / vol_max стенда; без ML; Σ IS — 2022–2025, портфель 36 пар; DD — maxDD IS)")
    out += table("m1_V11A", "2. Срезы ATR % в процентах цены — квантили по пулу недавних сигналов портфеля (pf100), каркасы без фильтра ранга; без ML")
    text = "\n".join(out)
    open(os.path.join(OUT_DIR, "m1_V11_table.md"), "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
