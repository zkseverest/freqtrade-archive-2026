"""
Grid 1h / 4h, часть 1, блок M4 (бриф §2.6 M4): приёмка ML-узлов по отчёту стенда `gh_report.py` (узлы файла носителя: 0 — носитель без ML, 1 — base_dp, далее гейты).
По каждому ML-узлу (36 пар):
  (1) гейт M на портфеле 36 пар;
  (2) против носителя (узел 0): PF выше в ≥ 3 годах из 4 ИЛИ (USDT/год ≥ носителя И мин. PF выше И maxDD ниже) — «ML как стабилизация»;
  (3) лучше правила: тот же критерий (2) против лучшего узла-правила файла (veto:ref_* / abs:ref_*) по доходу на K2;
  (4) плато: соседние значения порога q (±0.1) того же вида / головы (а для mae — соседние H при том же q) проходят (1) и (2);
  подмножества 10 / 26 — PF по годам и USDT/год (информация); 2026 — Σ (один взгляд). Плацебо ML (200 розыгрышей) и сиды — отдельным прогоном для прошедших (1)–(4).
⛔ Порога доли оставленных сделок нет (`feedback_ml_filter_no_trade_floor`): N/год — информация.
    python analytics/runs/grid_range/gh_ml_accept.py --nodes out/h_11/report_4h_nodes.csv --out out/h_11/accept_4h
"""
from __future__ import annotations

import argparse
import os
import re
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2022, 2023, 2024, 2025]


def ml_of(label: str) -> str:
    m = re.search(r"\[([^\]]+)\]", label)
    return m.group(1) if m else ""


def vs(r: pd.Series, b: pd.Series) -> Dict:
    beat = int(sum(r[f"PF{y}"] > b[f"PF{y}"] for y in YEARS))
    stab = bool(r["usdt_y"] >= b["usdt_y"] and r["PFmin"] > b["PFmin"] and r["DD"] < b["DD"])
    return {"beat": beat, "stab": stab, "ok": beat >= 3 or stab}


def neighbors(ml: str, hs: List[int]) -> List[str]:
    """Соседи гейта по порогу q (±0.1) и для вето mae — по H (соседние значения сетки hs при той же q): строки-спецификации."""
    out = []
    m = re.fullmatch(r"(veto|seek):([a-z_0-9]+):([0-9.]+)", ml)
    if m:
        kind, head, q = m.group(1), m.group(2), float(m.group(3))
        for dq in (-0.1, 0.1):
            out.append(f"{kind}:{head}:{round(q + dq, 3):g}")
        mh = re.fullmatch(r"mae_(\d+)", head)
        if mh and int(mh.group(1)) in hs:
            i = hs.index(int(mh.group(1)))
            for j in (i - 1, i + 1):
                if 0 <= j < len(hs):
                    out.append(f"{kind}:mae_{hs[j]}:{q:g}")
        return out
    m = re.fullmatch(r"abs:([a-z_0-9]+):([0-9.]+)", ml)
    if m:
        return [f"abs:{m.group(1)}:{x:g}" for x in (float(m.group(2)) - 0.5, float(m.group(2)) + 0.5)]
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    R = pd.read_csv(os.path.join(BASE, a.nodes), dtype={"subset": str})    # подмножества 10 / 26 / 36 — строкой (иначе фильтр «36» пуст)
    R["ml"] = R["label"].map(ml_of)
    rows = []
    for run, g in R.groupby("run", sort=False):
        g36 = g[g["subset"] == "36"].set_index("node")
        if 0 not in g36.index:
            continue
        base = g36.loc[0]
        rules = g36[g36["ml"].str.contains("ref_")]
        best_rule = rules.loc[rules["ret_K2"].idxmax()] if len(rules) else None
        by_ml = {r["ml"]: r for _, r in g36.iterrows()}
        hs = sorted({int(x) for x in re.findall(r"veto:mae_(\d+):", " ".join(by_ml))})
        for k, r in g36.iterrows():
            if k == 0:
                continue
            v = vs(r, base)
            vr = vs(r, best_rule) if best_rule is not None and "ref_" not in r["ml"] else {"beat": np.nan, "stab": False, "ok": np.nan}
            nb = [by_ml[n] for n in neighbors(r["ml"], hs) if n in by_ml]
            plateau = (len(nb) > 0 and all(bool(x["gateM"]) and vs(x, base)["ok"] for x in nb)) if nb else None
            sub = {}
            for s in ("10", "26"):
                x = g[(g["node"] == k) & (g["subset"] == s)]
                if len(x):
                    x = x.iloc[0]
                    sub[s] = (" / ".join(f"{x[f'PF{y}']:.2f}" for y in YEARS), x["usdt_y"])
            rows.append({"run": run, "node": k, "ml": r["ml"], "label": r["label"].split(" — ")[0], "gateM": bool(r["gateM"]),
                         "PF": " / ".join(f"{r[f'PF{y}']:.2f}" for y in YEARS), "PFmin": r["PFmin"], "usdt_y": r["usdt_y"], "N_y": r["N_y"], "DD": r["DD"],
                         "ret_K2": r["ret_K2"], "S2026": r.get("S2026", np.nan), "beat_base": v["beat"], "stab_base": v["stab"], "ok_base": v["ok"],
                         "best_rule": best_rule["ml"] if best_rule is not None else "", "ok_rule": vr["ok"], "plateau": plateau,
                         "pf10": sub.get("10", ("", np.nan))[0], "u10": sub.get("10", ("", np.nan))[1],
                         "pf26": sub.get("26", ("", np.nan))[0], "u26": sub.get("26", ("", np.nan))[1],
                         "base_usdt": base["usdt_y"], "base_PF": " / ".join(f"{base[f'PF{y}']:.2f}" for y in YEARS)})
    T = pd.DataFrame(rows)
    T["pass_1_4"] = T["gateM"] & T["ok_base"] & (T["ok_rule"].fillna(False) == True) & (T["plateau"] == True)  # noqa: E712
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    T.to_csv(out + ".csv", index=False)
    L = ["# Приёмка ML-узлов (M4, шаги 1–4; стенд 36 пар, IS 2022–2025)", "",
         "ok_base — против носителя (PF выше в ≥ 3 / 4 лет или USDT ≥ при мин. PF выше и DD ниже); ok_rule — то же против лучшего правила файла; plateau — соседи q / H проходят.", "",
         "| носитель | гейт | PF 22 / 23 / 24 / 25 | гейт M | USDT/год | носитель USDT | N/год | maxDD | доход на K2 | против носителя (лет / стаб.) | лучше правила | плато | 10: PF / USDT | 26: PF / USDT | 2026 | 1–4 |",
         "|---|---|---|---|---:|---:|---:|---:|---:|---|---|---|---|---|---:|---|"]
    for _, r in T.sort_values(["run", "ret_K2"], ascending=[True, False]).iterrows():
        L.append(f"| {r['run'].replace('h_11_', '')} | {r['ml']} | {r['PF']} | {'✓' if r['gateM'] else '✗'} | {r['usdt_y']:+.0f} | {r['base_usdt']:+.0f} | {r['N_y']:.0f} | "
                 f"{r['DD']:.0f} | {r['ret_K2']:.1f} | {int(r['beat_base'])}/4{' · стаб.' if r['stab_base'] else ''} {'✓' if r['ok_base'] else '✗'} | "
                 f"{'—' if pd.isna(r['ok_rule']) else ('✓' if r['ok_rule'] else '✗')} | {'—' if r['plateau'] is None else ('✓' if r['plateau'] else '✗')} | "
                 f"{r['pf10']} / {r['u10']:+.0f} | {r['pf26']} / {r['u26']:+.0f} | {r['S2026']:+.0f} | {'✓' if r['pass_1_4'] else ''} |")
    open(out + ".md", "w").write("\n".join(L) + "\n")
    n_pass = int(T["pass_1_4"].sum())
    print(f"узлов {len(T)}; гейт M {int(T['gateM'].sum())}; против носителя {int(T['ok_base'].sum())}; шаги 1–4 {n_pass}")
    print(T[T["pass_1_4"]][["run", "ml", "PF", "usdt_y", "base_usdt", "ret_K2", "S2026"]].to_string(index=False))
    print(f"→ {out}.md")


if __name__ == "__main__":
    main()
