"""
Grid 1h / 4h, часть 1, h·12 (блок M3): сводка «гейт × вариант модели» по отчёту стенда `gh_report.py` (прогоны h_12_<ТФ>_<вариант>_<носитель>, 36 пар, IS 2022–2025).
Для каждого гейта носителя и варианта дампа: гейт M, PF по годам, USDT/год, доход на K2, против носителя (PF выше в ≥ 3 годах из 4 или стабилизация), 2026.
Сиды 42 / 44 / 46 — медиана PF по каждому году и USDT/год, гейт M по медианам (протокол фабрики: подтверждение — медиана трёх сидов в каждом году IS).
    python analytics/runs/grid_range/gh_axis_table.py --nodes out/h_12/report_4h_nodes.csv --out out/h_12/axes_4h
"""
from __future__ import annotations

import argparse
import json
import os
import re
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2022, 2023, 2024, 2025]
VAR_ORDER = ["s42", "s44", "s46", "g0", "w730", "wm3", "mk", "xgb", "lin", "ter", "p8", "p25"]
VAR_WORD = {"s42": "опорная (LightGBM, P, окно 365, сид 42)", "s44": "сид 44", "s46": "сид 46", "g0": "окно растущее", "w730": "окно 730 дней",
            "wm3": "вес маски 3", "mk": "маска носителя вместо объединения", "xgb": "XGBoost", "lin": "линейная", "ter": "три модели по терцилям волатильности",
            "p8": "набор P8", "p25": "набор P25"}


def ml_of(label: str) -> str:
    m = re.search(r"\[([^\]]+)\]", label)
    return m.group(1) if m else ""


def gate_m(pfs: List[float]) -> bool:
    """Гейт M: PF ≥ 1.2 в каждом году IS и ≥ 1.5 в 3 из 4."""
    return all(p >= 1.2 for p in pfs) and sum(p >= 1.5 for p in pfs) >= 3


def vs_ok(pfs: List[float], usdt: float, pfmin: float, dd: float, b: pd.Series) -> bool:
    beat = sum(p > b[f"PF{y}"] for p, y in zip(pfs, YEARS))
    return beat >= 3 or (usdt >= b["usdt_y"] and pfmin > b["PFmin"] and dd < b["DD"])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    R = pd.read_csv(os.path.join(BASE, a.nodes), dtype={"subset": str})
    R = R[R["subset"] == "36"].copy()
    m = R["run"].str.extract(r"^h_12_(?P<tf>\dh)_(?P<var>[a-z0-9]+)_(?P<car>[a-z0-9]+)$")
    R = pd.concat([R, m], axis=1)
    R["ml"] = R["label"].map(ml_of)
    # метки: файл тегов узлов — по носителю (nodes_h_12_<ТФ>_<носитель>_tags.json), а не по тегу прогона (у gh_report метка без [ml])
    for (tf, car), idx in R.groupby(["tf", "car"]).groups.items():
        tp = os.path.join(BASE, f"nodes_h_12_{tf}_{car}_tags.json")
        if os.path.exists(tp):
            tags = json.load(open(tp))
            R.loc[idx, "ml"] = [ml_of(tags[int(k)]) if int(k) < len(tags) else "" for k in R.loc[idx, "node"]]
    rows: List[Dict] = []
    for (car, ml), g in R.groupby(["car", "ml"], sort=False):
        for _, r in g.iterrows():
            base = R[(R["car"] == car) & (R["var"] == r["var"]) & (R["node"] == 0)]
            if not len(base):
                continue
            b = base.iloc[0]
            pfs = [float(r[f"PF{y}"]) for y in YEARS]
            rows.append({"car": car, "ml": ml, "var": r["var"], "PF": pfs, "usdt": float(r["usdt_y"]), "K2": float(r["ret_K2"]), "DD": float(r["DD"]),
                         "N": float(r["N_y"]), "PFmin": float(r["PFmin"]), "gm": gate_m(pfs), "ok": vs_ok(pfs, r["usdt_y"], r["PFmin"], r["DD"], b) if ml != "none" else None,
                         "S2026": float(r.get("S2026", np.nan))})
    T = pd.DataFrame(rows)
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    T.assign(PF=T["PF"].map(lambda x: " / ".join(f"{p:.2f}" for p in x))).to_csv(out + ".csv", index=False)
    vars_ = [v for v in VAR_ORDER if v in set(T["var"])]
    L = [f"# h·12: оси модели — гейт × вариант (36 пар, IS 2022–2025; ячейка: гейт M ✓/✗ · против носителя ✓/✗ · USDT/год · доход на K2 % · 2026)", "",
         "Варианты: " + "; ".join(f"`{v}` — {VAR_WORD.get(v, v)}" for v in vars_), ""]
    L.append("| носитель | гейт | " + " | ".join(vars_) + " | медиана сидов 42/44/46: PF 22 / 23 / 24 / 25 · USDT · гейт M |")
    L.append("|---|---|" + "---|" * len(vars_) + "---|")
    summ: List[str] = []
    for (car, ml), g in T.groupby(["car", "ml"], sort=False):
        cells = []
        for v in vars_:
            x = g[g["var"] == v]
            if not len(x):
                cells.append("—")
                continue
            x = x.iloc[0]
            okc = "" if x["ok"] is None else ("✓" if x["ok"] else "✗")
            cells.append(f"{'M✓' if x['gm'] else 'M✗'}{okc} {x['usdt']:+.0f} {x['K2']:.1f}% {x['S2026']:+.0f}")
        sd = g[g["var"].isin(["s42", "s44", "s46"])]
        med = ""
        if len(sd) == 3:
            pm = [float(np.median([p[i] for p in sd["PF"]])) for i in range(4)]
            med = f"{' / '.join(f'{p:.2f}' for p in pm)} · {np.median(sd['usdt']):+.0f} · {'✓' if gate_m(pm) else '✗'}"
        L.append(f"| {car} | {ml} | " + " | ".join(cells) + f" | {med} |")
    for v in vars_:
        x = T[(T["var"] == v) & (T["ml"] != "none")]
        summ.append(f"{v}: гейт M {int(x['gm'].sum())} / {len(x)}, гейт M + против носителя {int((x['gm'] & x['ok'].astype(bool)).sum())}, "
                    f"лучший K2 {x['K2'].max():.1f} %")
    L += ["", "**По вариантам:** " + "; ".join(summ)]
    open(out + ".md", "w").write("\n".join(L) + "\n")
    print("\n".join(summ))
    print(f"→ {out}.md")


if __name__ == "__main__":
    main()
