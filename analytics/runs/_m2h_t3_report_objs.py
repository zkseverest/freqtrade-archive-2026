#!/usr/bin/env python3
"""
Эшелон 3 MACross-2h — список объектов для таблиц финального отчёта по парам (копия `_m2h_t2_report_objs.py` 15.10.2026; бриф Tier3 §8 п. 1), по паре:
база «чемпион» → лучший фильтр 1b (t3g) → лучший слой без ML 1c (t3s) → лучший выход без ML (t3bx) → лучшая докупка / связка без ML (t3ix / t3ixc, добавлено в t3) →
U2 (t3u) → носители A / B → лучшие точки осей фазы 4 (t3p4) и сетки докупки на носителях (t3ixm, добавлено в t3) → лучшие комбо (t3p4c, в т. ч. C6) →
та же конструкция без ML (t3p5b) → hold-out (t3p5h) → ноги портфелей. «Лучший» = максимум экв. (формула брифа) при ≥ 15 сделок/год IS.
Отличия от t2: префиксы `t3*`; добавлены 1c-слои t3ix / t3ixc и ось t3ixm (в эшелоне 3 они часть основного конвейера); U2-hold-out `t3p5uh_` убран (в эшелоне 3 нет).
Выход — CSV (pair, control, cfg, block) для `_m2h_t3_table.py --controls <csv>` (роль = block). Только stdlib.
ЗАПУСК (VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t3_report_objs.py pool.json analytics/runs/m2h/t3/frames.json legs.json > objs.csv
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
        rows += [(c, "1b лучший фильтр") for c in best(pool, p, "t3g_")]
        rows += [(c, "1c лучший слой без ML") for c in best(pool, p, "t3s_")]
        rows += [(c, "bx лучший выход без ML") for c in best(pool, p, "t3bx_")]
        rows += [(c, "1c лучшая докупка без ML") for c in best(pool, p, "t3ix_")]       # t3: докупка — часть 1c
        rows += [(c, "1c лучшая связка без ML") for c in best(pool, p, "t3ixc_")]      # t3: связки докупки — часть 1c
        rows += [(r["cfg"], "U2") for r in pool if r["cfg"].startswith(f"t3u_{p.lower()}_")]
        car = f.get("carriers") or {}
        for kk in ("A", "B"):
            if car.get(kk):
                rows.append((car[kk], f"носитель {kk}"))
        rows += [(c, "4 ось, лучшая точка") for c in best(pool, p, "t3p4_", 2)]
        rows += [(c, "4 докупка по касанию на носителе, лучшая точка") for c in best(pool, p, "t3ixm_")]   # t3: ось t3ixm фазы 4
        rows += [(c, "4 комбо") for c in best(pool, p, "t3p4c_", 3)]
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
            # к объектам фазы 4 — та же конструкция без ML (t3p5b) и hold-out (t3p5h, признаки 2022–2024), если посчитаны
            twins: list[tuple[str, str]] = []
            if c.startswith(("t3p4c_", "t3p4cx_", "t3p4_")):
                twins = [("t3p5b_" + c.split("_", 1)[1], "5 та же конструкция без ML"), ("t3p5h_" + c.split("_", 1)[1], "5 hold-out ML (признаки 2022–2024)")]
            elif c.startswith("t3u_"):                               # U2: та же конструкция без ML — `t3ub_<пара>_l1/l2` (hold-out U2 в эшелоне 3 нет)
                twins = [(f"t3ub_{p.lower()}_l{c[-1]}", "U2 та же конструкция без ML")]
            for tw, role in twins:
                if tw not in seen and os.path.exists(f"{ZD}/{tw}_2025.zip"):
                    seen.add(tw)
                    w.writerow([p, f["ch_cfg"], tw, role])


if __name__ == "__main__":
    main()
