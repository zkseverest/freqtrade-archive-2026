#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_auc_pivot.py` (не меняется): сводка AUC голов (`analytics/runs/m2h/t4/p0/auc.csv`) для OP / SUI. Отличия:
  • пары OP, SUI; AUC — непрерывный walk-forward по окну ML пары (`_m2h_t4_p2.sh`: входы OP с 2024-01-01, SUI с 2025-01-01), поэтому
    колонки годов — годы ML (2024, 2025, 2026; у SUI 2024 — «—»), а среднее / минимум AUC и средние ρ — по IS-годам окна ML ПАРЫ
    (`_m2h_t4_win.is_years(pair, True)`: OP 2024–2025, SUI 2025 — один год, пометка); 2026 — вне отбора, только показ;
  • колонка «окно IS (ML)»; пустые IS-строки не роняют расчёт (ρ — «—»). Справочно (бриф §4 «AUC голов — справочно»).
Ниже — шапка эшелона 3.

Эшелон 3 MACross-2h — сводка AUC голов фазы 0 (`analytics/runs/m2h/t3/p0/auc.csv`, 14.10.2026): пара × голова → AUC_stop по годам 2022–2026 и среднее IS 2022–2025,
ρ предсказания с собственной меткой (rho_own) и с R сделки (rho_R) — средние IS. Только stdlib.
ЗАПУСК (хост VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t4_auc_pivot.py [auc.csv]
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from _m2h_t4_win import PAIRS, is_years, years  # noqa: E402  окна лет по паре и классу (бриф §1.1)

# эшелон 3: PAIRS — 11 пар, IS = ("2022", "2023", "2024", "2025"); эшелон 4: PAIRS = ("OP", "SUI") из `_m2h_t4_win`, IS — окно ML пары
COLS: tuple[str, ...] = tuple(str(y) for y in sorted({y for p in PAIRS for y in years(p, True)}))   # годы ML пар: 2024, 2025, 2026


def ml_is(pair: str) -> tuple[str, ...]:
    """IS-годы окна ML пары строками (как колонка year в auc.csv)."""
    return tuple(str(y) for y in is_years(pair, True))


def win_txt(pair: str) -> str:
    """Подпись окна ML пары: «2024–2025» / «2025 (1 год)»."""
    ys = ml_is(pair)
    return f"{ys[0]}–{ys[-1]}" if len(ys) > 1 else f"{ys[0]} (1 год)"


def fnum(x: str | None) -> float:
    """Число из ячейки CSV; пусто → nan."""
    return float(x) if x not in ("", None) else float("nan")


def mean_txt(v: list[float], fmt: str) -> str:
    """Среднее по непустому списку без nan в формате `fmt`; пусто — «—»."""
    v = [x for x in v if x == x]
    return format(sum(v) / len(v), fmt) if v else "—"


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "analytics/runs/m2h/t4/p0/auc.csv"
    d: dict[tuple[str, str], dict[str, dict]] = defaultdict(dict)
    for r in csv.DictReader(open(path)):
        d[(r["pair"], f"{r['head']} H{r['H']}")][r["year"]] = r
    heads = sorted({h for _, h in d})
    wins = "; ".join(f"{p} {win_txt(p)}" for p in PAIRS)
    print(f"AUC_stop по годам (вне обучения, непрерывный walk-forward, каденция 30) · среднее IS окна ML пары ({wins}) · ρ своей метки / ρ с R (ср. IS)\n")
    print("| пара | голова | окно IS (ML) | " + " | ".join(COLS) + " | AUC ср IS | AUC мин IS | ρ своей метки | ρ с R |")
    print("|---|---|---|" + "---|" * len(COLS) + "---|---|---|---|")
    for p in PAIRS:
        IS, wtxt = ml_is(p), win_txt(p)
        for h in heads:
            ys = d.get((p, h))
            if not ys:
                continue
            a = {y: fnum(ys[y]["AUC_stop"]) for y in ys}
            ai = [a[y] for y in IS if y in a and a[y] == a[y]]
            ro = [fnum(ys[y]["rho_own"]) for y in IS if y in ys]
            rr = [fnum(ys[y]["rho_R"]) for y in IS if y in ys]
            cells = [f"{a[y]:.3f}" if y in a and a[y] == a[y] else "—" for y in COLS]
            print(f"| {p} | {h} | {wtxt} | " + " | ".join(cells) + f" | {mean_txt(ai, '.3f')} | {format(min(ai), '.3f') if ai else '—'} | "
                  f"{mean_txt(ro, '+.3f')} | {mean_txt(rr, '+.3f')} |")


if __name__ == "__main__":
    main()
