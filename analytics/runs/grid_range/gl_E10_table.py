"""
Grid-Range M, итерация 10 (решение пользователя 14.10): плацебо по Σ / DD и мин. PF для отсева по экстремуму (мерка пользователя — результат при равной просадке).
Источники: `out/m1_E10/placebo_dd.csv` (Σ / DD и мин. PF: факт, p50 / p95 розыгрышей, перцентиль), `out/m1_E10/placebo_ml.csv` (перцентиль PF по годам),
`out/m1_E10/digest.csv` (база носителей), `nodes_m1_E10_tags.json`.

    bash runs/run_py.sh analytics/runs/grid_range/gl_E10_table.py
Выход: out/m1_E10_table.md
"""
from __future__ import annotations

import json
import os
from typing import List

import numpy as np
import pandas as pd

OUT_DIR = os.environ.get("GL_OUT", "/home/dev/trade/analytics/runs/grid_range/out")
TAGS = os.environ.get("GL_TAGS", "/home/dev/trade/analytics/runs/grid_range") + "/nodes_m1_E10_tags.json"
YRS = [2022, 2023, 2024, 2025]
NAME = {"g": "G", "k1": "К1", "k3": "К3"}


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else str(v) for v in r.values) + " |")
    return "\n".join(lines)


def main() -> None:
    d = os.path.join(OUT_DIR, "m1_E10")
    pdd = pd.read_csv(os.path.join(d, "placebo_dd.csv"))
    pml = pd.read_csv(os.path.join(d, "placebo_ml.csv"))
    dig = pd.read_csv(os.path.join(d, "digest.csv"))
    tags = json.load(open(TAGS))
    rows, summ = [], []
    for c in ("g", "k1", "k3"):
        b = dig[(dig["carrier"] == c) & (dig["ml"] == "none")].iloc[0]
        rows.append({"носитель": NAME[c], "O": "—", "q": "—", "гейт": "база (без отсева)", "Σ IS": f"{b['S_IS']:+.0f}", "DD": int(b["DD"]),
                     "Σ / DD": round(b["S_IS"] / b["DD"], 2), "плацебо Σ / DD p50 · p95": "", "перц. Σ / DD": "", "мин. PF": b["PFmin"],
                     "плацебо мин. PF p50 · p95": "", "перц. мин. PF": "", "перц. PF 2022 / 23 / 24 / 25": "", "доля": 1.0, "Σ/DD > p95": "", "мин. PF > p95": ""})
        for o in (3, 12):
            for q in (0.3, 0.4):
                for kind, ml in (("модель", f"seek:ext_{o}:{q}"), ("правило ↓ (nref)", f"seek:nref_ext_{o}:{q}"), ("правило ↑ (ref)", f"seek:ref_ext_{o}:{q}")):
                    key = f"{c}|{ml}"
                    if key not in tags:
                        continue
                    k = tags.index(key)
                    r = pdd[pdd["node"] == k]
                    if r.empty:
                        continue
                    r = r.iloc[0]
                    g = dig[dig["node"] == k].iloc[0]
                    yr = pml[pml["node"] == k].copy()
                    yr["period"] = yr["period"].astype(str)
                    ranks = " / ".join(f"{float(yr.loc[yr['period'] == str(y), 'pf_rank'].iloc[0]):.2f}" if (yr["period"] == str(y)).any() else "—" for y in YRS)
                    sd_ok = bool(r["sd_real"] > r["sd_p95"])
                    pf_ok = bool(r["pfmin_real"] > r["pfmin_p95"])
                    rows.append({"носитель": NAME[c], "O": o, "q": q, "гейт": kind, "Σ IS": f"{r['sum_real']:+.0f}", "DD": int(r["dd_real"]),
                                 "Σ / DD": round(r["sd_real"], 2), "плацебо Σ / DD p50 · p95": f"{r['sd_p50']:.2f} · {r['sd_p95']:.2f}",
                                 "перц. Σ / DD": f"{r['sd_rank']:.3f}", "мин. PF": round(r["pfmin_real"], 2),
                                 "плацебо мин. PF p50 · p95": f"{r['pfmin_p50']:.2f} · {r['pfmin_p95']:.2f}", "перц. мин. PF": f"{r['pfmin_rank']:.3f}",
                                 "перц. PF 2022 / 23 / 24 / 25": ranks, "доля": g["N_share"], "Σ/DD > p95": "✓" if sd_ok else "✗",
                                 "мин. PF > p95": "✓" if pf_ok else "✗"})
                    summ.append({"kind": kind.split(" ")[0], "sd_ok": sd_ok, "pf_ok": pf_ok, "both": sd_ok and pf_ok,
                                 "ranks_pf_yr_95": sum(1 for y in YRS if (yr["period"] == str(y)).any()
                                                       and float(yr.loc[yr["period"] == str(y), "pf_rank"].iloc[0]) > 0.95)})
    out: List[str] = ["## 1. Плацебо по Σ / DD и мин. PF года (1000 розыгрышей случайного вето той же доли сигналов по паре и году, блоки — сутки; IS 2022–2025)\n",
                      md(pd.DataFrame(rows))]
    s = pd.DataFrame(summ)
    agg = []
    for kind, g in s.groupby("kind"):
        agg.append({"гейт": kind, "строк": len(g), "Σ / DD выше p95": int(g["sd_ok"].sum()), "мин. PF выше p95": int(g["pf_ok"].sum()),
                    "оба": int(g["both"].sum()), "лет с PF выше p95 (сумма по строкам)": int(g["ranks_pf_yr_95"].sum())})
    out += ["\n## 2. Итог: где факт выше p95 плацебо\n", md(pd.DataFrame(agg))]
    text = "\n".join(out)
    open(os.path.join(OUT_DIR, "m1_E10_table.md"), "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
