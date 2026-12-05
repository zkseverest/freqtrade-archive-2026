#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_p3_summary.py` (не меняется): сводка соло-гейтов фазы 3 для OP / SUI. Отличия от эшелона 3:
  • каталог `analytics/runs/m2h/t4/`, оценки `_m2h_t4_eval.py` (`p3/t4p3_eval.csv` и т. п.);
  • IS-годы — окно ML ПАРЫ (`_m2h_t4_win.is_years(pair, True)`: OP 2024–2025, SUI 2025 — один год, пометка «IS = 1 год»), не 2022–2025;
    фаза 3 — только ML-конфиги, поэтому окно ML у всех строк;
  • база (контроль) для «выше базы по экв. И PF мин» — числа контроля НА ОКНЕ ML пары из той же строки eval (`base_eq`, `base_PF_min`, `base_PF_avg`,
    `base_S2026`; бриф §1.1: сравнение ML ↔ без ML — только на общем окне ML и 2026); рядом — база на её полном окне без ML (`ctl_full_*`, справочно);
    eval-файлы фазы 1 / 1b (`p1/t4p1_eval.csv`, `g1b/t4g_eval.csv`) — только запасной источник, если в строке нет `base_*` (тогда пометка «полное окно»);
  • экв. — колонка `eq` eval (= ret_IS × N_yr, та же формула брифа §1), при её отсутствии — ret_IS × N_yr;
  • сделок/год базы на окне ML = base_eq / base_ret_IS (в eval нет base_N_yr; при base_ret_IS = 0 — «—»).
Ниже — шапка эшелона 3 (логика та же).

Эшелон 3 MACross-2h — сводка соло-гейтов фазы 3 (бриф Tier3 §4 «фаза 3»; 14.10.2026). Только для журнала директора:
ML-числа в промежуточные таблицы не идут (указание пользователя 09.10).

Вход: `<sub>/<tag>_eval.csv` (`_m2h_pairs_eval.py`: метрики ML-конфига, контроль, плацебо случайного отсева той же доли) +
метрики контролей из eval-файлов фазы 1 / G1b (`p1/t3p1_eval.csv`, `g1b/t3g_eval.csv`; контроль = база пары со слоями).
Экв. = 100·Σ USDT / Σ стейков × сделок/год (IS 2022–25) = ret_IS × N_yr. PF ср / мин — по годам IS.
Ориентиры: экв. ≥ 300, PF ср ≥ 1.5, все IS-годы ≥ 0 (Σ года ≥ 0), 2026 ≥ 0.
Выход (stdout, markdown): (1) по паре: база → число гейтов, число «выше базы по экв. И по PF мин», лучший по экв., лучший по PF мин,
ориентиры; (2) все строки пары с `--detail <пара>` (например BTC: проверка «не хуже случайного отсева» по плацебо).
Только stdlib. ЗАПУСК (хост VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t4_p3_summary.py [--eval p3/t4p3_eval.csv] [--detail OP]
"""
from __future__ import annotations

import argparse
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import is_years  # noqa: E402  окна лет по паре и классу (бриф §1.1)

T4 = Path("/root/freqtrade-ai/analytics/runs/m2h/t4")
CTRL_EVALS = ("p1/t4p1_eval.csv", "g1b/t4g_eval.csv")       # схема `_m2h_t4_eval.py` (ret_IS, N_yr, PF_min) — ПОЛНОЕ окно без ML; запасной источник
# эшелон 3: IS = ("2022", "2023", "2024", "2025") — общий; эшелон 4: окно ML пары (`ml_is`)


def ml_is(pair: str) -> tuple[str, ...]:
    """IS-годы окна ML пары строками (как суффиксы колонок S<год> eval)."""
    return tuple(str(y) for y in is_years(pair.upper(), True))


def win_txt(pair: str) -> str:
    """Подпись окна ML пары: «2024–2025» / «2025 (IS = 1 год)»."""
    ys = ml_is(pair)
    return f"{ys[0]}–{ys[-1]}" if len(ys) > 1 else f"{ys[0]} (IS = 1 год)"


def num(x: str | float | None) -> float:
    """Число из ячейки CSV; пусто / «—» → nan."""
    try:
        return float(x)  # type: ignore[arg-type]
    except (TypeError, ValueError):
        return float("nan")


def eq(r: dict) -> float:
    """USDT/год при стейке 100: колонка `eq` (= ret_IS (%) × сделок/год); нет — ret_IS × N_yr."""
    e = num(r.get("eq"))
    return e if e == e else num(r.get("ret_IS")) * num(r.get("N_yr"))


def years_ok(r: dict) -> bool:
    """Все IS-годы окна ML пары ≥ 0 по Σ USDT."""
    return all(num(r.get(f"S{y}")) >= 0 for y in ml_is(r["pair"]))


def orient(r: dict) -> str:
    """Отметки ориентиров: э(экв. ≥ 300) п(PF ср ≥ 1.5) г(годы ≥ 0) 6(2026 ≥ 0); выполненные — заглавной ✓."""
    marks = [("экв", eq(r) >= 300), ("PF", num(r.get("PF_avg")) >= 1.5), ("годы", years_ok(r)), ("26", num(r.get("S2026")) >= 0)]
    return " ".join(f"{k}{'✓' if ok else '✗'}" for k, ok in marks)


def load_ctrl() -> dict[str, dict]:
    """Метрики контролей по имени конфига из eval-файлов фазы 1 / 1b (первое вхождение; ПОЛНОЕ окно без ML — запасной источник)."""
    out: dict[str, dict] = {}
    for f in CTRL_EVALS:
        p = T4 / f
        if not p.exists():
            continue
        for r in csv.DictReader(open(p)):
            out.setdefault(r["cfg"], r)
    return out


def base_ml(r: dict) -> dict | None:
    """Контроль строки eval на окне ML пары (колонки base_*): псевдострока eq / PF_avg / PF_min / S2026 / N_yr; нет base_eq — None."""
    be, br = num(r.get("base_eq")), num(r.get("base_ret_IS"))
    if be != be:
        return None
    return {"eq": be, "PF_avg": r.get("base_PF_avg"), "PF_min": r.get("base_PF_min"), "S2026": r.get("base_S2026"),
            "N_yr": be / br if br == br and br != 0 else float("nan")}


def base_full(r: dict) -> dict:
    """Контроль строки eval на его полном окне без ML (колонки ctl_full_*; справочно)."""
    return {"eq": r.get("ctl_full_eq"), "PF_avg": r.get("ctl_full_PF_avg"), "PF_min": r.get("ctl_full_PF_min"),
            "S2026": r.get("base_S2026"), "N_yr": r.get("ctl_full_N_yr"), "win": r.get("ctl_full_win", "")}


def row(tag: str, r: dict) -> str:
    """Ячейки: экв. · PF ср · PF мин · 2026 Σ · сделок/год."""
    n = num(r.get("N_yr"))
    return (f"`{tag}` {eq(r):+.0f} · {num(r.get('PF_avg')):.2f} · {num(r.get('PF_min')):.2f} · "
            f"{num(r.get('S2026')):+.0f} · {f'{n:.0f}' if n == n else '—'}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--eval", default="p3/t4p3_eval.csv")
    ap.add_argument("--detail", nargs="*", default=[], help="пары для построчной таблицы (как в CSV, напр. OP)")
    a = ap.parse_args()
    rows = [r for r in csv.DictReader(open(T4 / a.eval)) if r.get("status", "ok") == "ok"]
    ctrl = load_ctrl()
    pairs: dict[str, list[dict]] = {}
    for r in rows:
        pairs.setdefault(r["pair"], []).append(r)
    print(f"Сводка {a.eval}: {len(rows)} конфигов. Ячейка: экв. USDT/год · PF ср IS · PF мин IS · 2026 Σ · сделок/год; "
          f"IS = окно ML пары ({', '.join(f'{p} {win_txt(p)}' for p in sorted(pairs))}); база сравнивается на том же окне ML\n")
    print("| пара | окно IS (ML) | база (контроль) на окне ML | база на полном окне без ML (справочно) | гейтов | выше базы по экв. И PF мин | "
          "лучший по экв. · плацебо % | лучший по PF мин · плацебо % | ориентиры лучшего по экв. |")
    print("|---|---|---|---|---|---|---|---|---|")
    for p, rs in sorted(pairs.items()):
        ctl = rs[0]["control"]
        bm = base_ml(rs[0])
        if bm is None and ctl in ctrl:                                             # запасной источник — полное окно без ML (пометка)
            bm = {**ctrl[ctl], "_full": True}
        bf = base_full(rs[0])
        up = [r for r in rs if base_ml(r) is not None and eq(r) > num(r.get("base_eq")) and num(r["PF_min"]) > num(r.get("base_PF_min"))]
        be = max(rs, key=eq)
        bp = max(rs, key=lambda r: num(r["PF_min"]))
        bcell = (row(ctl, bm) + (" (⚠️ полное окно без ML)" if bm.get("_full") else "")) if bm else ctl + " (нет метрик)"
        print(f"| {p} | {win_txt(p)} | {bcell} | {row(ctl, bf)} ({bf['win']}) | {len(rs)} | {len(up)} | "
              f"{row(be['cfg'], be)} · {be.get('placebo_pct', '')} | {row(bp['cfg'], bp)} · {bp.get('placebo_pct', '')} | {orient(be)} |")
    for p in a.detail:
        rs = sorted(pairs.get(p, []), key=lambda r: r["cfg"])
        print(f"\n**{p}** (IS = окно ML {win_txt(p)}) — все гейты (плацебо % = перцентиль Σ IS факта среди случайных отсевов той же доли сделок контроля; "
              f"< 50 — хуже случайного; штатное плацебо смещено — К3 только `_m2h_t4_gate_decomp.py`)\n")
        print("| конфиг | экв. | PF ср | PF мин | 2026 | сделок/год | ×базы (доход на капитал, окно ML) | плацебо % | p95 плацебо Σ |")
        print("|---|---|---|---|---|---|---|---|---|")
        for r in rs:
            print(f"| `{r['cfg']}` | {eq(r):+.0f} | {num(r['PF_avg']):.2f} | {num(r['PF_min']):.2f} | {num(r.get('S2026')):+.0f} | "
                  f"{num(r['N_yr']):.0f} | {num(r.get('x_base')):.2f} | {r.get('placebo_pct', '')} | {r.get('placebo_p95', '')} |")


if __name__ == "__main__":
    main()
