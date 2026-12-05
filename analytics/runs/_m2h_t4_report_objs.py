#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_report_objs.py` (не меняется): список объектов для таблиц финального отчёта по парам OP, SUI (бриф §8 п. 1).
Отличия от t3:
  • префиксы `t4*`, реестр `analytics/runs/m2h/t4/frames.json`;
  • «лучший» = максимум экв. по IS-годам КЛАССА конфига (бриф §1.1, `_m2h_t4_win.py`: без ML OP 2023–2025 / SUI 2024–2025, с ML OP 2024–2025 / SUI 2025),
    делитель — число IS-лет окна (было `/ 4`); ≥ 15 сделок/год IS — как в t3; класс — `freqai.enabled` записи пула (`_m2h_t4_summary_pool.py`);
  • двойники фазы 5: та же конструкция без ML `t4p5b_<so>` и hold-out `t4p5h_<so>` (+ `t4p5hx_<so>` — hold-out объектов расширенного движка, если директор
    назовёт их так); подпись hold-out — по паре: OP «признаки 2023–2024, проверка 2025», SUI «признаки 2024 (один год), проверка 2025» (бриф §4 фаза 5);
  • у таблицы `_m2h_t4_table.py --controls objs.csv` окно IS — по паре и классу строки; для сравнения «ML ↔ без ML» — `--win ml` (база на окне ML пары).
Исходная шапка: Эшелон 3 MACross-2h — список объектов для таблиц финального отчёта по парам (копия `_m2h_t2_report_objs.py` 15.10.2026; бриф Tier3 §8 п. 1), по паре:
база «чемпион» → лучший фильтр 1b (t3g) → лучший слой без ML 1c (t3s) → лучший выход без ML (t3bx) → лучшая докупка / связка без ML (t3ix / t3ixc, добавлено в t3) →
U2 (t3u) → носители A / B → лучшие точки осей фазы 4 (t3p4) и сетки докупки на носителях (t3ixm, добавлено в t3) → лучшие комбо (t3p4c, в т. ч. C6) →
та же конструкция без ML (t3p5b) → hold-out (t3p5h) → ноги портфелей. «Лучший» = максимум экв. (формула брифа) при ≥ 15 сделок/год IS.
Отличия t3 от t2: префиксы `t3*`; добавлены 1c-слои t3ix / t3ixc и ось t3ixm (в эшелоне 3 они часть основного конвейера); U2-hold-out `t3p5uh_` убран (в эшелоне 3 нет).
Выход — CSV (pair, control, cfg, block) для `_m2h_t4_table.py --controls <csv>` (роль = block). Только stdlib.
ЗАПУСК (VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t4_report_objs.py pool.json analytics/runs/m2h/t4/frames.json legs.json > objs.csv
"""
from __future__ import annotations

import csv
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import WIN, is_years  # noqa: E402

ZD = "backtest_results/m2h/m2h"
HO_TXT = {"OP": "признаки 2023–2024, проверка 2025", "SUI": "признаки 2024 (один год), проверка 2025"}   # бриф §4 фаза 5


def own_is(r: dict) -> tuple[int, ...]:
    """IS-годы записи пула: поле `win`, иначе — по паре и классу конфига."""
    if r.get("win"):
        return tuple(r["win"]["IS"])
    d = r.get("cfgd") or {}
    return is_years(d["pair"], bool(d.get("ml")))


def eqv(r: dict) -> tuple[float, float] | None:
    """(экв. стейк 100, сделок/год) по IS-годам окна класса или None, если годов не хватает."""
    y = {int(k): v for k, v in r["years"].items()}
    IS = own_is(r)
    if any(k not in y for k in IS):
        return None
    s, n, st = sum(y[k]["S"] for k in IS), sum(y[k]["N"] for k in IS), sum(y[k]["ST"] for k in IS)
    return ((100 * s / st) * n / len(IS) if st else 0.0), n / len(IS)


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
        if p not in WIN:                                           # t4: только пары эшелона 4
            continue
        rows: list[tuple[str, str]] = [(f["ch_cfg"], "база «чемпион»")]
        rows += [(c, "1b лучший фильтр") for c in best(pool, p, "t4g_")]
        rows += [(c, "1c лучший слой без ML") for c in best(pool, p, "t4s_")]
        rows += [(c, "bx лучший выход без ML") for c in best(pool, p, "t4bx_")]
        rows += [(c, "1c лучшая докупка без ML") for c in best(pool, p, "t4ix_")]       # t3: докупка — часть 1c
        rows += [(c, "1c лучшая связка без ML") for c in best(pool, p, "t4ixc_")]      # t3: связки докупки — часть 1c
        rows += [(r["cfg"], "U2") for r in pool if r["cfg"].startswith(f"t4u_{p.lower()}_")]
        car = f.get("carriers") or {}
        for kk in ("A", "B"):
            if car.get(kk):
                rows.append((car[kk], f"носитель {kk}"))
        rows += [(c, "4 ось, лучшая точка") for c in best(pool, p, "t4p4_", 2)]
        rows += [(c, "4 докупка по касанию на носителе, лучшая точка") for c in best(pool, p, "t4ixm_")]   # t3: ось t3ixm фазы 4
        rows += [(c, "4 комбо") for c in best(pool, p, "t4p4c_", 3)]
        for key in ("P1", "P2", "P3"):
            leg = (legs.get(key) or {}).get("legs", {}).get(p)
            if leg:
                rows.append((leg[0], f"нога {key}"))
        seen: set[str] = set()
        for c, b in rows:
            if c in seen:
                continue
            seen.add(c)
            if not os.path.exists(f"{ZD}/{c}_2025.zip"):            # 2025 есть во всех окнах §1.1
                continue
            w.writerow([p, f["ch_cfg"], c, b])
            # к объектам фазы 4 — та же конструкция без ML (t4p5b) и hold-out (t4p5h / t4p5hx, признаки по паре — HO_TXT), если посчитаны
            twins: list[tuple[str, str]] = []
            if c.startswith(("t4p4c_", "t4p4cx_", "t4p4_")):
                so = c.split("_", 1)[1]
                twins = [("t4p5b_" + so, "5 та же конструкция без ML"), ("t4p5h_" + so, f"5 hold-out ML ({HO_TXT.get(p, '')})"),
                         ("t4p5hx_" + so, f"5 hold-out ML, расширенный движок ({HO_TXT.get(p, '')})")]
            elif c.startswith("t4u_"):                               # U2: та же конструкция без ML — `t4ub_<пара>_l1/l2`
                twins = [(f"t4ub_{p.lower()}_l{c[-1]}", "U2 та же конструкция без ML")]
            for tw, role in twins:
                if tw not in seen and os.path.exists(f"{ZD}/{tw}_2025.zip"):
                    seen.add(tw)
                    w.writerow([p, f["ch_cfg"], tw, role])


if __name__ == "__main__":
    main()
