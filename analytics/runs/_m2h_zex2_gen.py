#!/usr/bin/env python3
"""
Трек ZEC 2h, этап 4-бис (22.09.2026): продолжение по самой сильной оси — ТАЙМ-БАРЬЕР.

В батче `zex` удлинение тайм-барьера дало лучший результат из всех четырёх этапов: доход на вложенный капитал
7.86 % (A) и 8.31 % (B) при 72 барах против 4.26 % и 4.29 % при 36 (контроль), средний стейк тот же (~100).
Механизм (лог причин выхода, A 2025): часть сделок, раньше закрывавшихся по времени с малым плюсом, доходит
до тейка (11 тейков вместо 6, средняя прибыль 65 % против 53 %) ценой роста числа стопов (21 против 15).

Батч `zex2` — три блока:
  1) дальше по оси: `max_bars` ∈ {96, 120, 144} (6 конфигов);
  2) комбинации лучшего тайм-барьера с выходными надстройками, которые были не хуже контроля:
     mb72 + тейк-трейл 0.5, mb48 + тейк-трейл 0.5, mb72 + трейл по закрытиям 2.0 (6);
  3) проверка mb72 и mb48 на сидах 44 и 46 (8) — устойчивость к сиду по протоколу ветки.

ЗАПУСК (VPS-2, docker): python _m2h_zex2_gen.py [--write]
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
OUT = ROOT / "analytics/runs/m2h/zex2"
CARRIER = {"A": "zsz_A_w2_0.5", "B": "zsz_B_w2_0.5"}
LONGER = (96, 120, 144)
COMBOS = [("mb72tt0.5", {"max_bars": 72, "tp_trail_atr": 0.5}),
          ("mb48tt0.5", {"max_bars": 48, "tp_trail_atr": 0.5}),
          ("mb72tr2", {"max_bars": 72, "runner_mode": "trailc", "runner_trail_atr": 2.0})]
SEED_CHECK = (72, 48)
SEEDS = (44, 46)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    queue = []

    for tag, carrier in CARRIER.items():
        src = json.loads((CDIR / f"{carrier}.json").read_text())

        def put(name: str, patch: dict, seed: int | None = None) -> None:
            c = copy.deepcopy(src)
            c["macross"].update(patch)
            if seed is not None:
                c["freqai"]["model_training_parameters"]["seed"] = seed
            c["freqai"]["identifier"] = name
            c["bot_name"] = f"MACross-2H-{name}"
            if a.write:
                (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            queue.append(f"ZEX2\tm2h/{name}\t-\tXGBoostMultiMACross\n")

        for n in LONGER:
            put(f"zex2_{tag}_mb{n}", {"max_bars": n})
        for suffix, patch in COMBOS:
            put(f"zex2_{tag}_{suffix}", patch)
        for mb in SEED_CHECK:
            for seed in SEEDS:
                put(f"zex2_{tag}_mb{mb}_s{seed}", {"max_bars": mb}, seed=seed)

    if a.write:
        (OUT / "run_queue_zex2.tsv").write_text("".join(queue))
    print(f"этап 4-бис (тайм-барьер): {len(queue)} конфигов × 5 лет = {len(queue) * 5} прогонов")


if __name__ == "__main__":
    main()
