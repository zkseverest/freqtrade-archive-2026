#!/usr/bin/env python3
"""
Генератор конфигов батча `mt` — выход по слому быстрой EMA после доли тейка (ZEC 2h, 25.09.2026).

Носители: `zcb_A_k4`, `zcb_B_k4` (ML, сид 42) и `zbl_k4` (база без ML с теми же слоями: сайзинг
«нед. тренд ×2.0/×0.5», интра 0.35/2.0 по касанию, тайм-барьер 72). Меняется ТОЛЬКО секция
`macross.maturn` (модуль `strategies_macross2h/exit_maturn.py`).

⚠️ У всех вариантов одного ML-носителя общий `freqai.identifier` (`mt_A_k4` / `mt_B_k4`): контрольный
прогон (`ctl`, без правила) обучает модели и сохраняет предсказания окон, варианты их переиспользуют —
ML-сигналы входа у вариантов те же бит-в-бит, отличаются только выходы. Вариант `chk` (правило
взведено при 99×тейка — не срабатывает никогда) обязан совпасть с `ctl` бит-в-бит: проверка переиспользования.

Запуск (VPS-2): python3 analytics/runs/_m2h_mt_gen.py  → configs/pairs/m2h/mt_*.json + run_queue_mt.tsv
"""
from __future__ import annotations

import copy
import json
import os

B = os.environ.get("FT_ROOT", "/root/freqtrade-ai")
SRC = {"A": "zcb_A_k4", "B": "zcb_B_k4", "bl": "zbl_k4"}

VARIANTS: dict[str, dict] = {
    "ctl": {},
    "chk": {"mode": "add", "act": 99},
    "notp": {"mode": "solo", "act": 99},
    "a09": {"mode": "add", "act": 0.9, "th_after": 0.0},
    "s09": {"mode": "solo", "act": 0.9, "th_after": 0.0},
    "s10": {"mode": "solo", "act": 1.0, "th_after": 0.0},
    "a08f": {"mode": "add", "act": 0.8, "th_after": 0.1, "before_min": 0.4},
    "a09f": {"mode": "add", "act": 0.9, "th_after": 0.05, "before_min": 0.6},
    "s09f": {"mode": "solo", "act": 0.9, "th_after": 0.3, "before_min": 0.6},
    "s08f": {"mode": "solo", "act": 0.8, "th_after": 0.3, "before_min": 0.3, "before_max": 0.6},
}


def main() -> None:
    """Пишет конфиги и очередь (группа = носитель; контроль ML-носителя — первым)."""
    queue: list[str] = []
    for car, src in SRC.items():
        with open(os.path.join(B, "configs", "pairs", "m2h", f"{src}.json")) as f:
            base = json.load(f)
        for vk, mt in VARIANTS.items():
            if car == "bl" and vk == "chk":
                continue                              # у базы нет предсказаний — проверка не нужна
            cfg = copy.deepcopy(base)
            name = f"mt_{car}_k4_{vk}"
            cfg["bot_name"] = f"MACross-2H-{name}"
            if mt:
                cfg["macross"]["maturn"] = mt
            if cfg.get("freqai", {}).get("enabled"):
                cfg["freqai"]["identifier"] = f"mt_{car}_k4"
            with open(os.path.join(B, "configs", "pairs", "m2h", f"{name}.json"), "w") as f:
                json.dump(cfg, f, indent=2, ensure_ascii=False)
            model = "base" if car == "bl" else "XGBoostMultiMACross"
            queue.append(f"MT_{car}\tm2h/{name}\t-\t{model}")
    with open(os.path.join(B, "run_queue_mt.tsv"), "w") as f:
        f.write("\n".join(queue) + "\n")
    print(f"конфигов {len(queue)} → run_queue_mt.tsv")


if __name__ == "__main__":
    main()
