#!/usr/bin/env python3
"""
Трек ZEC 2h: подтверждение комбо на сидах 44/46 (23.09.2026, «прогнать комбо и подтвердить результаты»).

Проверяются четыре комбинации из батча `zcb`, по две на каждую ось интереса:
  k4 — сайзинг + интра 0.35/2.0 касание + тайм-барьер 72 (лучший доход на капитал: A 8.93 %, B 8.50 %);
  k1 — то же + тейк-трейл 0.5 (A 8.28 %, B 8.47 %);
  k5 — сайзинг + интра + тайм-барьер 48 (лучший минимальный PF: A 0.83; лучший 2026: B +597);
  k2 — то же + тейк-трейл 0.5 (A PF мин 0.79, 2026 +279).
Контроль сида 42 уже посчитан в `zcb`.

ЗАПУСК (VPS-2, docker): python _m2h_zcs_gen.py [--write]
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
OUT = ROOT / "analytics/runs/m2h/zcs"
COMBOS = ("k4", "k1", "k5", "k2")
SEEDS = (44, 46)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    queue = []
    for tag in ("A", "B"):
        for key in COMBOS:
            src = json.loads((CDIR / f"zcb_{tag}_{key}.json").read_text())
            for seed in SEEDS:
                c = copy.deepcopy(src)
                c["freqai"]["model_training_parameters"]["seed"] = seed
                name = f"zcs_{tag}_{key}_s{seed}"
                c["freqai"]["identifier"] = name
                c["bot_name"] = f"MACross-2H-{name}"
                if a.write:
                    (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
                queue.append(f"ZCS\tm2h/{name}\t-\tXGBoostMultiMACross\n")
    if a.write:
        (OUT / "run_queue_zcs.tsv").write_text("".join(queue))
    print(f"подтверждение комбо на сидах: {len(queue)} конфигов × 5 лет = {len(queue) * 5} прогонов")


if __name__ == "__main__":
    main()
