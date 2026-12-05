"""
Grid 1h / 4h, часть 1, блок P — P4 (бриф §2.7): 2026 и стоп-кластеры для паузы после стопов. По прогону `gh_pause.py` (узлы: носитель без паузы и вариант):
(1) 2026 «месяц»: Σ по месяцу выхода (36 пар) носитель / вариант, вклад 10 / 26 пар; (2) «пара × месяц» 2026 для варианта (Σ, по паре); (3) дни стоп-кластеров
носителя (≥ 3 разных пар закрыты стопом за сутки по дню выхода) по годам: Σ сделок, ОТКРЫТЫХ в этот день и следующий, у носителя и у варианта — сколько кластерных
дней пауза закрыла (вариант без новых входов в эти дни).
    python analytics/runs/grid_range/gh_p2026.py --tag h_14_1h --base 0 --var 4 --out out/h_14/p2026_1h
"""
from __future__ import annotations

import argparse
import os
from typing import List

import pandas as pd

from analytics.runs.grid_range.gh_report import P10

BASE = "/home/dev/trade/analytics/runs/grid_range"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--base", type=int, default=0)
    ap.add_argument("--var", type=int, required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    t = pd.read_feather(os.path.join(BASE, "out", a.tag, "trades.feather"))
    t["open"] = pd.to_datetime(t["open"], utc=True)
    t["close"] = t["open"] + pd.to_timedelta(t["dur_h"], unit="h")
    t["sub"] = t["pair"].map(lambda p: "10" if p in P10 else "26")
    b, v = t[t["node"] == a.base], t[t["node"] == a.var]
    L: List[str] = [f"# Блок P — 2026 и стоп-кластеры: `{a.tag}` узел {a.var} против носителя (узел {a.base})", ""]
    rows = []
    for nm, d in (("носитель", b), ("пауза", v)):
        x = d[d["close"].dt.year == 2026]
        g = x.groupby(x["close"].dt.month)["pnl"].sum()
        for m, s in g.items():
            rows.append({"строка": nm, "месяц": int(m), "Σ": round(float(s), 0)})
        rows.append({"строка": nm, "месяц": "итого", "Σ": round(float(x["pnl"].sum()), 0)})
        rows.append({"строка": nm + " 10 пар", "месяц": "итого", "Σ": round(float(x[x["sub"] == "10"]["pnl"].sum()), 0)})
        rows.append({"строка": nm + " 26 пар", "месяц": "итого", "Σ": round(float(x[x["sub"] == "26"]["pnl"].sum()), 0)})
    M = pd.DataFrame(rows).pivot_table(index="строка", columns="месяц", values="Σ", aggfunc="sum", fill_value=0)
    L += ["## 2026 по месяцам выхода (Σ USDT, 36 пар; январь — 13 октября)", "", "```", M.to_string(), "```", ""]
    x = v[v["close"].dt.year == 2026]
    pm = x.pivot_table(index="pair", columns=x["close"].dt.month, values="pnl", aggfunc="sum", fill_value=0).round(0)
    pm["Σ"] = pm.sum(axis=1)
    L += ["## 2026 «пара × месяц» у варианта с паузой (Σ USDT)", "", "```", pm.sort_values("Σ").to_string(), "```", ""]
    # кластерные дни носителя
    st = b[b["reason"] == "stop"]
    day_pairs = st.groupby(st["close"].dt.floor("D"))["pair"].nunique()
    cl_days = day_pairs[day_pairs >= 3].index
    crow = []
    for dday in cl_days:
        w0, w1 = dday, dday + pd.Timedelta(days=2)
        sb = b[(b["open"] >= w0) & (b["open"] < w1)]
        sv = v[(v["open"] >= w0) & (v["open"] < w1)]
        crow.append({"день": dday.strftime("%Y-%m-%d"), "год": dday.year, "пар со стопом": int(day_pairs[dday]),
                     "входов носителя (день + след.)": len(sb), "Σ носителя": round(float(sb["pnl"].sum()), 0),
                     "входов с паузой": len(sv), "Σ с паузой": round(float(sv["pnl"].sum()), 0)})
    C = pd.DataFrame(crow)
    if len(C):
        Y = C.groupby("год").agg(дней=("день", "size"), входов_носителя=("входов носителя (день + след.)", "sum"), Σ_носителя=("Σ носителя", "sum"),
                                 входов_с_паузой=("входов с паузой", "sum"), Σ_с_паузой=("Σ с паузой", "sum"))
        L += ["## Дни стоп-кластеров носителя (≥ 3 разных пар со стопом за сутки) — входы в этот день и следующий", "", "```", Y.to_string(), "```", "",
              "### 2026 по дням", "", "```", C[C["год"] == 2026].to_string(index=False), "```", ""]
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out + ".md", "w").write("\n".join(L) + "\n")
    print("\n".join(L[:40]))


if __name__ == "__main__":
    main()
