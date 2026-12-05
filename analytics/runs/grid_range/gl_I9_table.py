"""
Grid-Range M, итерация 9 (решение пользователя 14.10): «невидимый график» — улучшается ли результат узлов БЕЗ паттерн-баров на пересобранных свечах.

Варианты: 2h фаза 0 (биржевые свечи с диска, опорный), 2h фаза 0 из 1h (сверка сборки), 2h фаза 1 (сдвиг 1 ч), 3h фазы 0 / 1 / 2 (свечи из 1h; окна в барах как на 2h,
окна в днях — в днях, барьер 96 ч — в часах; без ML). Узлы: gw, gn, gw8 (= gn8), k6, k6_8, k6g (К6 с решёткой 1.25 % × 2) без ML + ML-гейты k6 / gw8 (только 2h, дампы фаз 0 / 1).
Источник — `out/m1_I9_<вариант>/digest.csv`. Вывод: доля узлов, где вариант выше опорного по Σ IS, мин. PF и просадке (ниже = лучше).

    bash runs/run_py.sh analytics/runs/grid_range/gl_I9_table.py
Выход: out/m1_I9_table.md
"""
from __future__ import annotations

import os
from typing import Dict, List

import numpy as np
import pandas as pd

OUT_DIR = os.environ.get("GL_OUT", "/home/dev/trade/analytics/runs/grid_range/out")
YRS = [2022, 2023, 2024, 2025]
VARIANTS = [("2h ф0 (биржевые)", "m1_I9_2h_f0"), ("2h ф0 из 1h (сверка)", "m1_I9_2h_r0"), ("2h ф1", "m1_I9_2h_f1"),
            ("3h ф0", "m1_I9_3h_f0"), ("3h ф1", "m1_I9_3h_f1"), ("3h ф2", "m1_I9_3h_f2")]
REF = "m1_I9_2h_f0"
INVISIBLE = ["m1_I9_2h_f1", "m1_I9_3h_f0", "m1_I9_3h_f1", "m1_I9_3h_f2"]
NAME = {"gw": "GW (ранг 0.5, обе)", "gn": "GN (0.65, обе)", "gw8": "GN8 = GW8 (0.8, обе)", "k6": "К6 (0.65, лонг)", "k6_8": "К6_8 (0.8, лонг)",
        "k6g": "К6, решётка 1.25 % × 2"}


def md(df: pd.DataFrame) -> str:
    cols = list(df.columns)
    lines = ["| " + " | ".join(map(str, cols)) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else str(v) for v in r.values) + " |")
    return "\n".join(lines)


def label(car: str, ml: str) -> str:
    return NAME.get(car, car) + ("" if ml == "none" else f" + `{ml}`")


def main() -> None:
    dig: Dict[str, pd.DataFrame] = {}
    for _, tag in VARIANTS:
        p = os.path.join(OUT_DIR, tag, "digest.csv")
        if os.path.exists(p):
            d = pd.read_csv(p)
            d["key"] = d["carrier"] + "|" + d["ml"]
            dig[tag] = d.set_index("key")
    out: List[str] = []
    # сверка сборки 2h фаза 0 из 1h против биржевых свечей
    if REF in dig and "m1_I9_2h_r0" in dig:
        a, b = dig[REF], dig["m1_I9_2h_r0"]
        com = [k for k in b.index if k in a.index]
        same = [k for k in com if all(abs(float(a.loc[k, c]) - float(b.loc[k, c])) < 1e-6 for c in ["N_IS", "S_IS", "S2026"] + [f"PF{y}" for y in YRS])]
        out.append(f"## 0. Сверка: 2h фаза 0, собранная из 1h, против биржевых 2h — совпали {len(same)} из {len(com)} узлов\n")
    # главная таблица «узел × ТФ / фаза»
    keys = list(dig[REF].index) if REF in dig else []
    rows = []
    for k in keys:
        car, ml = k.split("|", 1)
        for vname, tag in VARIANTS:
            if tag not in dig or k not in dig[tag].index or tag == "m1_I9_2h_r0":
                continue
            r = dig[tag].loc[k]
            rows.append({"узел": label(car, ml), "ML": "нет" if ml == "none" else "да", "ТФ / фаза": vname,
                         "PF 2022 / 23 / 24 / 25": " / ".join(f"{r[f'PF{y}']:.2f}" for y in YRS), "мин": r["PFmin"],
                         "гейт M": "✓" if str(r["gateM"]) == "True" else "✗", "Σ IS": f"{r['S_IS']:+.0f}", "USDT/год": f"{r['usd_yr']:+.0f}",
                         "сделок/год": r["N_yr"], "DD": int(r["DD"]), "доход %/год": r["roc"], "2026": f"{r['S2026']:+.0f}"})
    out.append("\n## 1. Узел × ТФ / фаза (Σ IS — 2022–2025, портфель 36 пар, стейк 100 × 3 на ногу; DD — maxDD IS; 2026 — один взгляд)\n")
    out.append(md(pd.DataFrame(rows)))
    # доли: вариант против опорного (2h фаза 0)
    summ = []
    for tag in INVISIBLE:
        if tag not in dig or REF not in dig:
            continue
        for grp, flt in (("без ML", lambda k: k.endswith("|none")), ("ML", lambda k: not k.endswith("|none"))):
            com = [k for k in dig[tag].index if k in dig[REF].index and flt(k)]
            if not com:
                continue
            a, b = dig[REF].loc[com], dig[tag].loc[com]
            s_up = int((b["S_IS"] > a["S_IS"]).sum())
            p_up = int((b["PFmin"] > a["PFmin"]).sum())
            d_dn = int((b["DD"] < a["DD"]).sum())
            all3 = int(((b["S_IS"] > a["S_IS"]) & (b["PFmin"] > a["PFmin"]) & (b["DD"] < a["DD"])).sum())
            m_ok = int((b["gateM"].astype(str) == "True").sum())
            summ.append({"вариант": dict((t, v) for v, t in VARIANTS)[tag], "узлы": grp, "n": len(com), "Σ IS выше": f"{s_up}/{len(com)}",
                         "мин. PF выше": f"{p_up}/{len(com)}", "просадка ниже": f"{d_dn}/{len(com)}", "все три": f"{all3}/{len(com)}",
                         "гейт M (вариант / опорный)": f"{m_ok} / {int((a['gateM'].astype(str) == 'True').sum())}",
                         "медиана Σ: вариант / опорный": f"{b['S_IS'].median():+.0f} / {a['S_IS'].median():+.0f}"})
    out.append("\n## 2. Пересобранные свечи против биржевых 2h фазы 0 (доля узлов, где вариант лучше)\n")
    out.append(md(pd.DataFrame(summ)))
    text = "\n".join(out)
    open(os.path.join(OUT_DIR, "m1_I9_table.md"), "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
