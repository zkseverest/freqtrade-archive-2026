#!/usr/bin/env python3
"""
Эшелон 2 MACross-2h — список объектов для таблиц §12.1 финального отчёта (бриф §8 п. 1), по паре:
база «чемпион» → лучший фильтр 1b → лучший слой без ML 1c → лучший выход без ML (t2bx) → U2 → носители A / B → лучшие точки осей фазы 4 →
лучшие комбо → та же конструкция без ML (t2p5b) → hold-out (t2p5h) → ноги портфелей. «Лучший» = максимум экв. (формула брифа) при ≥ 15 сделок/год IS.
Выход — CSV (pair, control, cfg, block) для `_m2h_t2_table.py --controls <csv>` (роль = block). Только stdlib.
ЗАПУСК (VPS-2): python3 analytics/runs/_m2h_t2_report_objs.py pool.json frames.json legs.json > objs.csv
"""
from __future__ import annotations

import csv
import json
import os
import sys

IS = (2022, 2023, 2024, 2025)
ZD = "backtest_results/m2h/m2h"


def eqv(r: dict) -> tuple[float, float] | None:
    """(экв. стейк 100, сделок/год) по IS-годам или None, если годов не хватает."""
    y = {int(k): v for k, v in r["years"].items()}
    if any(k not in y for k in IS):
        return None
    s, n, st = sum(y[k]["S"] for k in IS), sum(y[k]["N"] for k in IS), sum(y[k]["ST"] for k in IS)
    return ((100 * s / st) * n / 4 if st else 0.0), n / 4


def best(pool: list[dict], pair: str, pref: str, k: int = 1, ml: bool | None = None) -> list[str]:
    """k лучших по экв. конфигов пары с префиксом `pref` (≥ 15 сделок/год IS)."""
    c = []
    for r in pool:
        d = r.get("cfgd") or {}
        if d.get("pair") != pair or not r["cfg"].startswith(pref) or (ml is not None and bool(d.get("ml")) != ml):
            continue
        m = eqv(r)
        if m and m[1] >= 15:
            c.append((m[0], r["cfg"]))
    return [x[1] for x in sorted(c, reverse=True)[:k]]


def main() -> None:
    pool, fr, legs = json.load(open(sys.argv[1])), json.load(open(sys.argv[2])), json.load(open(sys.argv[3]))
    w = csv.writer(sys.stdout)
    w.writerow(["pair", "control", "cfg", "block"])
    for p, f in fr.items():
        rows: list[tuple[str, str]] = [(f["ch_cfg"], "база «чемпион»")]
        rows += [(c, "1b лучший фильтр") for c in best(pool, p, "t2g_")]
        rows += [(c, "1c лучший слой без ML") for c in best(pool, p, "t2s_")]
        rows += [(c, "bx лучший выход без ML") for c in best(pool, p, "t2bx_")]
        rows += [(r["cfg"], "U2") for r in pool if r["cfg"].startswith(f"t2u_{p.lower()}_")]
        car = f.get("carriers") or {}
        for kk in ("A", "B"):
            if car.get(kk):
                rows.append((car[kk], f"носитель {kk}"))
        rows += [(c, "4 ось, лучшая точка") for c in best(pool, p, "t2p4_", 2)]
        rows += [(c, "4 комбо") for c in best(pool, p, "t2p4c_", 3)]
        for key in ("P1", "P2", "P3"):
            leg = (legs.get(key) or {}).get("legs", {}).get(p)
            if leg:
                rows.append((leg[0], f"нога {key}"))
        seen: set[str] = set()
        for c, b in rows:
            if c in seen:
                continue
            seen.add(c)
            if not os.path.exists(f"{ZD}/{c}_2025.zip"):
                continue
            w.writerow([p, f["ch_cfg"], c, b])
            # к объектам фазы 4 — та же конструкция без ML (t2p5b) и hold-out (t2p5h, признаки 2022–2024), если посчитаны
            twins: list[tuple[str, str]] = []
            if c.startswith(("t2p4c_", "t2p4_")):
                twins = [("t2p5b_" + c.split("_", 1)[1], "5 та же конструкция без ML"), ("t2p5h_" + c.split("_", 1)[1], "5 hold-out ML (признаки 2022–2024)")]
            elif c.startswith("t2u_"):                               # U2: та же конструкция без ML — `t2ub_<пара>_l1/l2`; hold-out — `t2p5uh_*`
                twins = [(f"t2ub_{p.lower()}_l{c[-1]}", "U2 та же конструкция без ML"), ("t2p5uh_" + c.split("_", 1)[1], "5 hold-out ML (признаки 2022–2024)")]
            for tw, role in twins:
                if tw not in seen and os.path.exists(f"{ZD}/{tw}_2025.zip"):
                    seen.add(tw)
                    w.writerow([p, f["ch_cfg"], tw, role])


if __name__ == "__main__":
    main()
