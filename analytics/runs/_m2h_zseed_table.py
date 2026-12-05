#!/usr/bin/env python3
"""
Трек ZEC 2h: сводка «конфиг × сид × год» для топ-15 кандидатов (сид 42 — батчи `zvt`/`zd`, сиды 44/46 — батч `zseed`).
21.09.2026. Плюс разброс по сидам (медиана, размах, худший сид) и проверка вариантов `…_f` (своя 2-я голова у соло).

ЗАПУСК (VPS-2, docker): python _m2h_zseed_table.py
"""
from __future__ import annotations

import argparse
from pathlib import Path

import pandas as pd

REPORTS = Path("/freqtrade/analytics/runs/m2h/batch_reports")
IS = ("2022", "2023", "2024", "2025")
SEEDS = (42, 44, 46)


def load() -> dict[str, pd.DataFrame]:
    return {b: pd.read_csv(REPORTS / f"{b}_report.csv").set_index("cfg") for b in ("zvt", "zd", "zseed")}


def cellv(v: str) -> tuple[float, float, int]:
    if not isinstance(v, str) or v.strip() in ("", "—"):
        return float("nan"), float("nan"), 0
    s, p, n = v.split("/")
    return float(s), float(p), int(n)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--top", type=int, default=15)
    a = ap.parse_args()
    rep = load()
    rank = pd.read_csv(REPORTS / "zec_rank.csv").head(a.top)
    base = rep["zvt"].loc["zvt_none"]

    rows, summ = [], []
    for i, r in rank.iterrows():
        cfg = r["cfg"]
        src = rep[r["батч"]]
        per_seed = {}
        for seed in SEEDS:
            key = cfg if seed == 42 else f"zs{seed}_{cfg}"
            tab = src if seed == 42 else rep["zseed"]
            if key not in tab.index:
                continue
            row = tab.loc[key]
            years = {y: cellv(row[y]) for y in IS}
            pfs = [v[1] for v in years.values()]
            s26, p26, _ = cellv(row.get("2026", "—"))
            per_seed[seed] = (float(row["usdt_is"]), min(pfs), sum(pfs) / len(pfs), int(row["years_ge_gate"]),
                              int(row["n_year"]), s26, p26)
            rows.append({"№": int(r["№"]), "конфиг": cfg, "сид": seed,
                         **{y: row[y] for y in IS}, "Σ IS": round(float(row["usdt_is"])),
                         "PF мин": round(min(pfs), 2), "лет PF≥1.15": int(row["years_ge_gate"]),
                         "сделок/год": int(row["n_year"]), "2026": f"{s26:+.0f}/{p26:.2f}"})
        if len(per_seed) < 2:
            continue
        sis = [v[0] for v in per_seed.values()]
        pmn = [v[1] for v in per_seed.values()]
        gates = [v[3] for v in per_seed.values()]
        s26 = [v[5] for v in per_seed.values()]
        summ.append({"№": int(r["№"]), "конфиг": cfg, "сидов": len(per_seed),
                     "Σ IS по сидам": " / ".join(f"{v:.0f}" for v in sis),
                     "Σ IS медиана": round(float(pd.Series(sis).median())),
                     "Σ IS худший": round(min(sis)), "размах": round(max(sis) - min(sis)),
                     "PF мин по сидам": " / ".join(f"{v:.2f}" for v in pmn),
                     "PF мин худший": round(min(pmn), 2),
                     "лет PF≥1.15": " / ".join(str(v) for v in gates),
                     "2026 по сидам": " / ".join(f"{v:+.0f}" for v in s26)})
    det = pd.DataFrame(rows)
    sm = pd.DataFrame(summ).sort_values("Σ IS медиана", ascending=False)
    det.to_csv(REPORTS / "zseed_by_seed.csv", index=False)
    sm.to_csv(REPORTS / "zseed_summary.csv", index=False)

    # проверка вариантов «своя 2-я голова» (соло-конфиги): сравнение по сидам с исходными
    chk = []
    for cfg in rank["cfg"]:
        for seed in SEEDS:
            k = f"zs{seed}_{cfg}_f"
            if k not in rep["zseed"].index:
                continue
            f = rep["zseed"].loc[k]
            o_key = cfg if seed == 42 else f"zs{seed}_{cfg}"
            o_tab = rep[rank.set_index("cfg").loc[cfg, "батч"]] if seed == 42 else rep["zseed"]
            if o_key not in o_tab.index:
                continue
            o = o_tab.loc[o_key]
            chk.append({"конфиг": cfg, "сид": seed,
                        "Σ IS исходный": round(float(o["usdt_is"])), "Σ IS своя 2-я голова": round(float(f["usdt_is"])),
                        "сделок/год": f"{int(o['n_year'])} → {int(f['n_year'])}",
                        "совпало": "да" if abs(float(o["usdt_is"]) - float(f["usdt_is"])) < 0.5
                                   and int(o["n_year"]) == int(f["n_year"]) else "НЕТ"})
    with pd.option_context("display.width", 320, "display.max_columns", 40):
        print(f"=== устойчивость к сиду, топ-{a.top} (база без ML: Σ IS {base['usdt_is']:.0f} / PF мин {base['pf_min']}) ===")
        print(sm.to_string(index=False))
        print("\n=== подробно: конфиг × сид × год (Σ / PF / сделок) ===")
        print(det.to_string(index=False))
        if chk:
            print("\n=== соло-конфиги: вторая голова на СВОЁМ наборе против набора первой головы ===")
            print(pd.DataFrame(chk).to_string(index=False))
    print(f"\nCSV: {REPORTS}/zseed_summary.csv · {REPORTS}/zseed_by_seed.csv")


if __name__ == "__main__":
    main()
