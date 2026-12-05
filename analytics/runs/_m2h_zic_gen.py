#!/usr/bin/env python3
"""
Трек ZEC 2h, этап 3 плана пользователя (21.09.2026): ИНТРА-КОРИДОР — свип «где докупать и где продавать».

Носитель — конфиг этапа 2 с лучшим доходом на вложенный капитал: `zsz_<A|B>_w2_0.5`
(недельный тренд: вверх ×2.0, вниз ×0.5; доход на стейк 4.26 % и 4.29 % против 2.33 % и 2.23 % без сайзинга).
Контрольные строки батча: носитель без интра (`zic_<A|B>_none`) — он же строка `zsz_<A|B>_w2_0.5`.

Интра-контур движка (`macross.intra`, нужен `position_adjustment_enable: true`):
  pullback_atr — откат k·ATR от цены первого входа → ДОКУПКА (ордер с тегом `intra_add`);
  target_atr   — цель m·ATR от цены докупки → ЧАСТИЧНЫЙ ВЫХОД этого объёма (тег `intra_target`);
  trigger      — "closed_bar" (касание уровня закрытым баром, дефолт) либо "rate" (касание ценой внутри бара).

Сетка: k ∈ {0.25, 0.35, 0.5, 0.75} × m ∈ {1.0, 1.5, 2.0, 2.5} на триггере closed_bar (16),
плюс лучшие по журналу k=0.35 × m ∈ {1.5, 2.0} на триггере rate (2) — сравнение способа срабатывания.

ЗАПУСК (VPS-2, docker): python _m2h_zic_gen.py [--write]
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
OUT = ROOT / "analytics/runs/m2h/zic"
CARRIER = {"A": "zsz_A_w2_0.5", "B": "zsz_B_w2_0.5"}
PULL = (0.25, 0.35, 0.5, 0.75)
TARGET = (1.0, 1.5, 2.0, 2.5)
RATE_EXTRA = [(0.35, 1.5), (0.35, 2.0)]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    queue, made = [], []

    for tag, carrier in CARRIER.items():
        src = json.loads((CDIR / f"{carrier}.json").read_text())

        def put(name: str, intra: dict | None) -> None:
            c = copy.deepcopy(src)
            if intra is None:
                c["macross"].pop("intra", None)
                c.pop("position_adjustment_enable", None)
            else:
                c["macross"]["intra"] = intra
                c["position_adjustment_enable"] = True
            c["freqai"]["identifier"] = name
            c["bot_name"] = f"MACross-2H-{name}"
            if a.write:
                (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            queue.append(f"ZIC\tm2h/{name}\t-\tXGBoostMultiMACross\n")
            made.append(name)

        put(f"zic_{tag}_none", None)
        for k in PULL:
            for m in TARGET:
                put(f"zic_{tag}_k{k:g}m{m:g}", {"enabled": True, "pullback_atr": k, "target_atr": m})
        for k, m in RATE_EXTRA:
            put(f"zic_{tag}_k{k:g}m{m:g}r", {"enabled": True, "pullback_atr": k, "target_atr": m, "trigger": "rate"})

    if a.write:
        (OUT / "run_queue_zic.tsv").write_text("".join(queue))
    print(f"этап 3 (интра-коридор): {len(queue)} конфигов × 5 лет = {len(queue) * 5} прогонов; носители {CARRIER}")


if __name__ == "__main__":
    main()
