#!/usr/bin/env python3
"""
Эшелон 3 MACross-2h — сводка соло-гейтов фазы 3 (бриф Tier3 §4 «фаза 3»; 14.10.2026). Только для журнала директора:
ML-числа в промежуточные таблицы не идут (указание пользователя 09.10).

Вход: `<sub>/<tag>_eval.csv` (`_m2h_pairs_eval.py`: метрики ML-конфига, контроль, плацебо случайного отсева той же доли) +
метрики контролей из eval-файлов фазы 1 / G1b (`p1/t3p1_eval.csv`, `g1b/t3g_eval.csv`; контроль = база пары со слоями).
Экв. = 100·Σ USDT / Σ стейков × сделок/год (IS 2022–25) = ret_IS × N_yr. PF ср / мин — по годам IS.
Ориентиры: экв. ≥ 300, PF ср ≥ 1.5, все IS-годы ≥ 0 (Σ года ≥ 0), 2026 ≥ 0.
Выход (stdout, markdown): (1) по паре: база → число гейтов, число «выше базы по экв. И по PF мин», лучший по экв., лучший по PF мин,
ориентиры; (2) все строки пары с `--detail <пара>` (например BTC: проверка «не хуже случайного отсева» по плацебо).
Только stdlib. ЗАПУСК (хост VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t3_p3_summary.py [--eval p3/t3p3_eval.csv] [--detail BTC]
"""
from __future__ import annotations

import argparse
import csv
from pathlib import Path

T3 = Path("/root/freqtrade-ai/analytics/runs/m2h/t3")
CTRL_EVALS = ("p1/t3p1_eval.csv", "g1b/t3g_eval.csv")       # схема `_m2h_pairs_eval.py` (ret_IS, N_yr, PF_min); frames_eval — другая схема
IS = ("2022", "2023", "2024", "2025")


def num(x: str) -> float:
    """Число из ячейки CSV; пусто / «—» → nan."""
    try:
        return float(x)
    except (TypeError, ValueError):
        return float("nan")


def eq(r: dict) -> float:
    """USDT/год при стейке 100: ret_IS (%) × сделок/год."""
    return num(r.get("ret_IS")) * num(r.get("N_yr"))


def years_ok(r: dict) -> bool:
    """Все IS-годы ≥ 0 по Σ USDT."""
    return all(num(r.get(f"S{y}")) >= 0 for y in IS)


def orient(r: dict) -> str:
    """Отметки ориентиров: э(экв. ≥ 300) п(PF ср ≥ 1.5) г(годы ≥ 0) 6(2026 ≥ 0); выполненные — заглавной ✓."""
    marks = [("экв", eq(r) >= 300), ("PF", num(r.get("PF_avg")) >= 1.5), ("годы", years_ok(r)), ("26", num(r.get("S2026")) >= 0)]
    return " ".join(f"{k}{'✓' if ok else '✗'}" for k, ok in marks)


def load_ctrl() -> dict[str, dict]:
    """Метрики контролей по имени конфига из eval-файлов фазы 1 / G1b (первое вхождение)."""
    out: dict[str, dict] = {}
    for f in CTRL_EVALS:
        p = T3 / f
        if not p.exists():
            continue
        for r in csv.DictReader(open(p)):
            out.setdefault(r["cfg"], r)
    return out


def row(tag: str, r: dict) -> str:
    """Ячейки: экв. · PF ср · PF мин · 2026 Σ · сделок/год."""
    return (f"`{tag}` {eq(r):+.0f} · {num(r.get('PF_avg')):.2f} · {num(r.get('PF_min')):.2f} · "
            f"{num(r.get('S2026')):+.0f} · {num(r.get('N_yr')):.0f}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--eval", default="p3/t3p3_eval.csv")
    ap.add_argument("--detail", nargs="*", default=[], help="пары для построчной таблицы (как в CSV, напр. BTC)")
    a = ap.parse_args()
    rows = [r for r in csv.DictReader(open(T3 / a.eval)) if r.get("status", "ok") == "ok"]
    ctrl = load_ctrl()
    pairs: dict[str, list[dict]] = {}
    for r in rows:
        pairs.setdefault(r["pair"], []).append(r)
    print(f"Сводка {a.eval}: {len(rows)} конфигов. Ячейка: экв. USDT/год · PF ср IS · PF мин IS · 2026 Σ · сделок/год\n")
    print("| пара | база (контроль) | гейтов | выше базы по экв. И PF мин | лучший по экв. · плацебо % | лучший по PF мин · плацебо % | ориентиры лучшего по экв. |")
    print("|---|---|---|---|---|---|---|")
    for p, rs in sorted(pairs.items()):
        c = ctrl.get(rs[0]["control"])
        beq, bpf = (eq(c), num(c.get("PF_min"))) if c else (float("nan"), num(rs[0].get("base_PF_min")))
        up = [r for r in rs if eq(r) > beq and num(r["PF_min"]) > bpf]
        be = max(rs, key=eq)
        bp = max(rs, key=lambda r: num(r["PF_min"]))
        print(f"| {p} | {row(rs[0]['control'], c) if c else rs[0]['control'] + ' (нет метрик)'} | {len(rs)} | {len(up)} | "
              f"{row(be['cfg'], be)} · {be.get('placebo_pct', '')} | {row(bp['cfg'], bp)} · {bp.get('placebo_pct', '')} | {orient(be)} |")
    for p in a.detail:
        rs = sorted(pairs.get(p, []), key=lambda r: r["cfg"])
        print(f"\n**{p}** — все гейты (плацебо % = перцентиль Σ IS факта среди случайных отсевов той же доли сделок контроля; < 50 — хуже случайного)\n")
        print("| конфиг | экв. | PF ср | PF мин | 2026 | сделок/год | ×базы (доход на капитал) | плацебо % | p95 плацебо Σ |")
        print("|---|---|---|---|---|---|---|---|---|")
        for r in rs:
            print(f"| `{r['cfg']}` | {eq(r):+.0f} | {num(r['PF_avg']):.2f} | {num(r['PF_min']):.2f} | {num(r.get('S2026')):+.0f} | "
                  f"{num(r['N_yr']):.0f} | {num(r.get('x_base')):.2f} | {r.get('placebo_pct', '')} | {r.get('placebo_p95', '')} |")


if __name__ == "__main__":
    main()
