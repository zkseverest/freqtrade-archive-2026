#!/usr/bin/env python3
"""
Трек ZEC 2h, этап 4 плана пользователя (21.09.2026): ВАРИАНТЫ ВЫХОДОВ (тейк, трейлинг, тайм-барьер).

Носители задаются аргументами `--carrier-a` / `--carrier-b` — лучшие конфиги предыдущего этапа
(по умолчанию конфиги этапа 3, интра-коридор поверх сайзинга).

Оси свипа (ключи секции `macross`):
  tr<D>   `runner_mode: "trailc"` + `runner_trail_atr: D` — тейк и тайм-барьер заменены трейлом по ЗАКРЫТИЯМ:
          выход, когда закрытие отступило на D·ATR от закрытого пика (§4.24);
  th      `runner_mode: "th"` — держать, пока тренд жив (спред и наклоны обеих EMA по закрытым барам);
  tt<D>   `tp_trail_atr: D` — касание тейка НЕ закрывает, а взводит трейлинг-замок «пик − D·ATR»;
  be<N>   `be12_bars: N` — с N-го бара стоп подтягивается к безубытку, если пик хода достигал 1.0 ATR;
  mb<N>   `max_bars: N` — тайм-барьер сделки (метка НЕ меняется: у обоих конфигов задан явный `label_bars`).

⛔ `tp_mult` и `sl_mult` в свип НЕ входят: они меняют метку головы, под которую отбирались признаки (правило #47),
и требовали бы переотбора наборов.

ЗАПУСК (VPS-2, docker): python _m2h_zex_gen.py --carrier-a <cfg> --carrier-b <cfg> [--write]
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

ROOT = Path("/freqtrade")
CDIR = ROOT / "configs/pairs/m2h"
OUT = ROOT / "analytics/runs/m2h/zex"
TRAILC = (2.0, 2.5, 3.0, 4.0)
TP_TRAIL = (0.5, 1.0, 1.5, 2.0)
BE = (6, 12)
MAX_BARS = (24, 48, 72)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--carrier-a", required=True)
    ap.add_argument("--carrier-b", required=True)
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    queue, made = [], []

    for tag, carrier in (("A", a.carrier_a), ("B", a.carrier_b)):
        src = json.loads((CDIR / f"{carrier}.json").read_text())

        def put(suffix: str, patch: dict) -> None:
            c = copy.deepcopy(src)
            c["macross"].update(patch)
            name = f"zex_{tag}_{suffix}"
            c["freqai"]["identifier"] = name
            c["bot_name"] = f"MACross-2H-{name}"
            if a.write:
                (CDIR / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False) + "\n")
            queue.append(f"ZEX\tm2h/{name}\t-\tXGBoostMultiMACross\n")
            made.append((name, suffix))

        put("none", {})                                            # контроль: носитель как есть
        for d in TRAILC:
            put(f"tr{d:g}", {"runner_mode": "trailc", "runner_trail_atr": d})
        put("th", {"runner_mode": "th"})
        for d in TP_TRAIL:
            put(f"tt{d:g}", {"tp_trail_atr": d})
        for n in BE:
            put(f"be{n}", {"be12_bars": n, "be12_min_peak_atr": 1.0})
        for n in MAX_BARS:
            put(f"mb{n}", {"max_bars": n})

    if a.write:
        (OUT / "run_queue_zex.tsv").write_text("".join(queue))
    print(f"этап 4 (выходы): {len(queue)} конфигов × 5 лет = {len(queue) * 5} прогонов; "
          f"носители A={a.carrier_a}, B={a.carrier_b}")


if __name__ == "__main__":
    main()
