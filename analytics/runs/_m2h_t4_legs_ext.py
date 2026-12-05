#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_legs_ext.py` (не меняется): ноги РАСШИРЕННОГО состава портфелей эшелона 4 (обе пары OP, SUI; бриф §8 п. 2 (4)).
Отличия от t3:
  • топ-5 — `_m2h_t4_report_render.pick` (окно пары и класса, бриф §1.1), метрики ноги — `_m2h_t4_legs.metrics` (IS-годы класса; делитель — число IS-лет);
  • пометка «К2-база» у ML-ноги — против базы «чемпион» на ОКНЕ ML пары (OP 2024–2025, SUI 2025), у ноги без ML — против базы на её окне;
  • пометка «ML 2022 с …» (1INCH / 1000SHIB эшелона 3) заменена на окно ноги («окно IS …», у SUI с ML — «IS = 1 год (2025)»);
  • «фаза 5» — по суффиксу имени в очереди `t4/p5/run_queue_t4p5b.tsv` (объекты фазы 5 эшелона 4 — из `t4p4c` и `t4p4cx`, а t3 восстанавливал только `t3p4c_`);
    нет очереди — пометка «вне фазы 5» у всех (t3 падал);
  • у портфелей в JSON — `ml` и `win` (пересечение IS-окон ног + 2026; `_m2h_t4_legs.common_win`).
Исходная шапка: Эшелон 3 MACross-2h — ноги РАСШИРЕННОГО состава портфелей (бриф Tier3 §8 п. 2 (4): «все пары, у которых есть вариант соответствующего класса;
у пар без 2026 > 0 — лучший без фильтра, с пометкой»; правило записано в журнал §9 15.10 15:05 ДО расчёта портфелей).
Ноги берутся из тех же таблиц «топ-5 по паре», что и в сводке (`_m2h_t3_report_render.pick`: 2026 > 0, иначе без фильтра; дубли по сделкам схлопнуты;
ранг = место по USDT/год 2022–2025 + место по PF ср 2022–2026), дефектные конфиги (`t3/defects.txt`) исключены до отбора:
  П1x (без ML) — первая строка топ-5 без ML пары;
  П2x (ML, прибыль) — среди топ-5 с ML пары максимум экв. (100·Σ IS / Σ стейков IS × сделок/год, формула брифа);
  П3x (ML, PF) — среди топ-5 с ML пары максимум PF ср IS 2022–2025 (равенство → экв.).
Пометки в описании ноги: «2026 ≤ 0 (вариантов с 2026 > 0 нет)», ориентиры, К2 (выше базы «чемпион» по экв. и PF мин), «фаза 5» (объект с плацебо и hold-out),
у ML 1INCH / 1000SHIB — неполный 2022 (ML с 13.07 / 26.11).
Только stdlib. ЗАПУСК (VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t4_legs_ext.py <pool.json> > legs_ext.json
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
POOL_PATH = sys.argv[1]
sys.argv = [sys.argv[0], POOL_PATH, "ml"]
import _m2h_t4_report_render as RR  # noqa: E402  (читает пул из sys.argv[1])
import _m2h_t4_legs as L  # noqa: E402
from _m2h_t4_win import is_years  # noqa: E402

T4 = Path("/root/freqtrade-ai/analytics/runs/m2h/t4")


def p5_suffixes() -> set[str]:
    """Суффиксы имён ML-объектов фазы 5 (`<so>` из `t4p5b_<so>` очереди базы с теми же слоями); объект = ML-конфиг с тем же суффиксом."""
    q = T4 / "p5" / "run_queue_t4p5b.tsv"
    if not q.exists():
        return set()
    return {ln.split("\t")[1].split("t4p5b_", 1)[1] for ln in q.read_text().splitlines() if ln.strip() and "t4p5b_" in ln}


def desc(cfg: str, m: dict, base: dict | None, ml: bool, pair: str, no_pos: bool, p5: set[str]) -> str:
    """Описание ноги: экв., PF ср / мин IS, 2026, окно и пометки."""
    s = f"экв. {m['eq']:+.0f}, PF ср {m['pf_avg']:.2f}, мин {m['pf_min']:.2f}, 2026 {m['s26']:+.0f}, сделок/год {m['nyr']:.0f}"
    s += " (ML, сид 42, каденция 30)" if ml else " (без ML)"
    marks = [f"окно IS {L.wtxt(m['IS'])}"]
    if no_pos:
        marks.append("2026 ≤ 0 — вариантов с 2026 > 0 нет")
    if m["eq"] >= 300 and m["pf_avg"] >= 1.5 and m["s26"] >= 0 and m.get("all_is_pos"):
        marks.append("ориентиры")
    if base and m["eq"] > base["eq"] and m["pf_min"] > base["pf_min"]:
        marks.append("К2-база" + (f" (база на окне ML {L.wtxt(base['IS'])})" if ml else ""))
    if ml:
        marks.append("фаза 5" if cfg.split("_", 1)[1] in p5 else "вне фазы 5")
    return s + ("; " + "; ".join(marks) if marks else "")


def main() -> None:
    bad = set((T4 / "defects.txt").read_text().split()) if (T4 / "defects.txt").exists() else set()
    RR.R.POOL[:] = [r for r in RR.R.POOL if r["cfg"] not in bad]
    raw = {r["cfg"]: r for r in json.load(open(POOL_PATH))}
    fr = json.load(open(T4 / "frames.json"))
    p5 = p5_suffixes()

    def met(cfg: str, IS: tuple[int, ...] | None = None) -> dict:
        m = L.metrics(raw[cfg], IS) or {}
        y = {int(k): v for k, v in raw[cfg]["years"].items()}
        m["all_is_pos"] = all(y[k]["S"] >= 0 for k in (IS or L.own_is(raw[cfg])) if k in y)
        return m

    # ключи P1 / P2 / P3 — как у расширенного состава эшелона 3 (палитра и имена PNG `_N` в `_m2h_t4_portfolios_slots.py`)
    out = {"P1": {"title": "Эшелон 4 · П1 расширенный — без ML, обе пары", "ml": False, "legs": {}},
           "P2": {"title": "Эшелон 4 · П2 расширенный — ML, лучшая прибыль, обе пары", "ml": True, "legs": {}},
           "P3": {"title": "Эшелон 4 · П3 расширенный — ML, лучший PF, обе пары", "ml": True, "legs": {}}}
    for p in RR.PAIRS:
        if p not in fr:
            continue
        ch = fr[p].get("ch_cfg")
        base = met(ch) if ch in raw else None                                # без ML — база на своём окне
        base_ml = met(ch, is_years(p, True)) if ch in raw else None          # ML — база на окне ML пары (бриф §1.1)
        top0, _, npos0, _ = RR.pick(p, False)
        if top0:
            c = top0[0]
            out["P1"]["legs"][p] = [c, desc(c, met(c), base, False, p, npos0 == 0, p5)]
        top1, _, npos1, _ = RR.pick(p, True)
        if top1:
            ms = {c: met(c) for c in top1}
            c2 = max(top1, key=lambda c: ms[c]["eq"])
            c3 = max(top1, key=lambda c: (ms[c]["pf_avg"], ms[c]["eq"]))
            out["P2"]["legs"][p] = [c2, desc(c2, ms[c2], base_ml, True, p, npos1 == 0, p5)]
            out["P3"]["legs"][p] = [c3, desc(c3, ms[c3], base_ml, True, p, npos1 == 0, p5)]
    for k in ("P1", "P2", "P3"):
        out[k]["win"] = L.common_win(list(out[k]["legs"]), out[k]["ml"])
    json.dump(out, sys.stdout, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
