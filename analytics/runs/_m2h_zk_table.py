#!/usr/bin/env python3
"""
Трек ZEC 2h, этап 1: сравнение ансамбля сидов K=1 / K=3 / K=5 для двух отобранных конфигов (21.09.2026).

K=1 — батчи `zd`/`zvt` (сид 42) и `zseed` (44, 46); K=3 — батч `zk3` (базы 42/45/48); K=5 — `zk5` (42/47/52).
Базовые сиды для K взяты с шагом ≥ K, поэтому под-модели соседних прогонов не пересекаются (ошибка #40).

ЗАПУСК (VPS-2, docker): python _m2h_zk_table.py
"""
from __future__ import annotations

from pathlib import Path

import pandas as pd

REPORTS = Path("/freqtrade/analytics/runs/m2h/batch_reports")
IS = ("2022", "2023", "2024", "2025")
CFGS = {"zd_r24c25_m12c40": "A · исход в R 24/25 % + MAE 12/40 %",
        "zvt_mae12_c40": "B · MAE 12 соло, отсечь 40 %"}
PLAN = {1: (42, 44, 46), 3: (42, 45, 48), 5: (42, 47, 52)}


def cellv(v: str) -> tuple[float, float, int]:
    if not isinstance(v, str) or v.strip() in ("", "—"):
        return float("nan"), float("nan"), 0
    s, p, n = v.split("/")
    return float(s), float(p), int(n)


def find(tabs: dict[str, pd.DataFrame], key: str):
    for t in tabs.values():
        if key in t.index:
            return t.loc[key]
    return None


def main() -> None:
    tabs = {}
    for b in ("zvt", "zd", "zseed", "zk3", "zk5"):
        p = REPORTS / f"{b}_report.csv"
        if p.exists():
            tabs[b] = pd.read_csv(p).set_index("cfg")
    base = tabs["zvt"].loc["zvt_none"]
    rows, summ = [], []
    for cfg, title in CFGS.items():
        for k, seeds in PLAN.items():
            vals = []
            for seed in seeds:
                key = (cfg if (k == 1 and seed == 42) else
                       f"zs{seed}_{cfg}" if k == 1 else f"zk{k}s{seed}_{cfg}")
                r = find(tabs, key)
                if r is None:
                    continue
                years = {y: cellv(r[y]) for y in IS}
                pfs = [v[1] for v in years.values()]
                s26, p26, _ = cellv(r.get("2026", "—"))
                vals.append((float(r["usdt_is"]), min(pfs), sum(pfs) / len(pfs), int(r["years_ge_gate"]),
                             int(r["n_year"]), s26, p26))
                rows.append({"конфиг": title, "K": k, "сид": seed,
                             **{y: r[y] for y in IS}, "Σ IS": round(float(r["usdt_is"])),
                             "PF мин": round(min(pfs), 2), "лет PF≥1.15": int(r["years_ge_gate"]),
                             "сделок/год": int(r["n_year"]), "2026": f"{s26:+.0f}/{p26:.2f}"})
            if not vals:
                continue
            sis = [v[0] for v in vals]
            summ.append({"конфиг": title, "K": k, "точек": len(vals),
                         "Σ IS по сидам": " / ".join(f"{v:.0f}" for v in sis),
                         "медиана": round(float(pd.Series(sis).median())), "худший": round(min(sis)),
                         "размах": round(max(sis) - min(sis)),
                         "PF мин": " / ".join(f"{v[1]:.2f}" for v in vals),
                         "PF ср": round(float(pd.Series([v[2] for v in vals]).mean()), 2),
                         "лет PF≥1.15": " / ".join(str(v[3]) for v in vals),
                         "сделок/год": " / ".join(str(v[4]) for v in vals),
                         "2026": " / ".join(f"{v[5]:+.0f}" for v in vals)})
    sm, det = pd.DataFrame(summ), pd.DataFrame(rows)
    sm.to_csv(REPORTS / "zk_summary.csv", index=False)
    det.to_csv(REPORTS / "zk_by_seed.csv", index=False)
    with pd.option_context("display.width", 320, "display.max_columns", 40):
        print(f"=== ансамбль сидов: K=1 / 3 / 5 (база без ML: Σ IS {base['usdt_is']:.0f} / PF мин {base['pf_min']}) ===")
        print(sm.to_string(index=False))
        print("\n=== подробно: конфиг × K × сид × год (Σ / PF / сделок) ===")
        print(det.to_string(index=False))
    print(f"\nCSV: {REPORTS}/zk_summary.csv · {REPORTS}/zk_by_seed.csv")


if __name__ == "__main__":
    main()
