#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — окна лет ЭШЕЛОНА 4 по паре и классу (бриф §1.1, решение пользователя 19.10.2026).

У OP и SUI нет четырёх IS-лет 2022–2025: первая сделка без ML = начало 2h-данных + прогрев 2 400 свечей (200 сут),
первая ML-сделка = ещё + 365 сут обучения. Поэтому годы прогонов и IS-годы метрик зависят от пары и класса (без ML / с ML):

  пара | годы без ML      | IS без ML       | годы с ML       | IS с ML
  OP   | 2023 2024 2025 2026 | 2023 2024 2025 | 2024 2025 2026  | 2024 2025
  SUI  | 2024 2025 2026      | 2024 2025      | 2025 2026       | 2025

Правила (бриф §1.1): метрики варианта — по IS-годам его класса; любое сравнение «ML против без ML» — только на общем окне ML
(IS с ML) и на 2026; 2026 = январь–август, вне отбора. Модуль — единая точка истины для генератора, раннера и оценок `t4`.
"""
from __future__ import annotations

import json
import re
from pathlib import Path

WIN: dict[str, dict[str, tuple[int, ...]]] = {
    "OP": {"base": (2023, 2024, 2025, 2026), "is_base": (2023, 2024, 2025), "ml": (2024, 2025, 2026), "is_ml": (2024, 2025)},
    "SUI": {"base": (2024, 2025, 2026), "is_base": (2024, 2025), "ml": (2025, 2026), "is_ml": (2025,)},
}
PAIRS: tuple[str, ...] = tuple(WIN)
OOS = 2026
ALL_YEARS: tuple[int, ...] = (2023, 2024, 2025, 2026)
CDIR = Path("/freqtrade/configs/pairs/m2h")
_NAME_RE = re.compile(r"^(?:t4[a-z0-9]*|v2b)_([a-z0-9]+)_")


def pair_of(cfg: str) -> str:
    """Пара по имени конфига эшелона 4: `t4p1_op_e10_40_s3t6_h48` → OP (второй токен имени); чемпионы `v2b_<пара>_r*` — тоже."""
    m = _NAME_RE.match(Path(cfg).name)
    if not m or m.group(1).upper() not in WIN:
        raise ValueError(f"пара не распознана в имени {cfg}")
    return m.group(1).upper()


def is_ml_cfg(cfg: str, cdir: Path = CDIR) -> bool:
    """ML-конфиг: в JSON есть блок `freqai` с enabled = true (база без ML — копия чемпиона v2b без блока freqai)."""
    p = cdir / f"{Path(cfg).name}.json"
    c = json.loads(p.read_text())
    return bool((c.get("freqai") or {}).get("enabled"))


def years(pair: str, ml: bool) -> tuple[int, ...]:
    """Годы прогонов пары и класса (включая 2026)."""
    return WIN[pair]["ml" if ml else "base"]


def is_years(pair: str, ml: bool) -> tuple[int, ...]:
    """IS-годы метрик пары и класса."""
    return WIN[pair]["is_ml" if ml else "is_base"]


def cfg_years(cfg: str, cdir: Path = CDIR) -> tuple[tuple[int, ...], tuple[int, ...]]:
    """(годы прогонов, IS-годы) конфига по его паре и классу."""
    p, ml = pair_of(cfg), is_ml_cfg(cfg, cdir)
    return years(p, ml), is_years(p, ml)


if __name__ == "__main__":
    import sys
    # для shell-раннера: `python3 _m2h_t4_win.py years <cfg> <base|ml>` → «2023 2024 2025 2026»
    if len(sys.argv) == 4 and sys.argv[1] == "years":
        print(" ".join(map(str, years(pair_of(sys.argv[2]), sys.argv[3] != "base"))))
    else:
        for p in PAIRS:
            print(p, WIN[p])
