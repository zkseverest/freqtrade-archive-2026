#!/usr/bin/env python3
"""Трек ZEC, батч z11 — сиды для топ-3 батча z10 по мин PF (протокол фабрики: сид 42 → топ-3 → сиды 44/46).

Топ-3 z10 (§27.18, сид 42):
  z10_sl14_e_q50_tr25   sl14 вето q0.5 + EmV + трейл 2.5 ATR   342 / 1.16  — единственный гейт 4/4 батча
  z10_sl14_e_q50_tr20   … + трейл 2.0 ATR                       369 / 1.03
  z10_eth14_e_q90_tr20  ETH-14 вето q0.9 + EmV + трейл 2.0 ATR  364 / 1.01
Сиды опоры sl14_e_q50 уже есть (z9_seed_e_sv_q50_s44/s46: мин PF 0.77 / 0.98); для eth14_e_q90 опора на сидах
не гонялась — добавляется без надстройки, чтобы отделить эффект трейла от эффекта сида.
8 конфигов × 5 лет = 40 прогонов. Идентификаторы FreqAI новые.
Запуск на VPS-2 (host python3): python3 analytics/runs/_m2h_zec_z11_gen.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

TRAIL = {2.0: "tr20", 2.5: "tr25"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--configs", default="/root/freqtrade-ai/configs/pairs/m2h")
    ap.add_argument("--queue", default="/root/freqtrade-ai/run_queue_z11.tsv")
    ap.add_argument("--grid", default="/root/freqtrade-ai/analytics/runs/m2h/zec_track/z11_grid.csv")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    cdir = Path(a.configs)
    plan = []   # (имя, исходный конфиг, сид, трейл или None)
    for seed in (44, 46):
        plan.append((f"z11_sl14_e_q50_tr25_s{seed}", "z8_z6_zec_e_sv_q50", seed, 2.5))
        plan.append((f"z11_sl14_e_q50_tr20_s{seed}", "z8_z6_zec_e_sv_q50", seed, 2.0))
        plan.append((f"z11_eth14_e_q90_tr20_s{seed}", "z9_cmp_eth14_e_q90", seed, 2.0))
        plan.append((f"z11_eth14_e_q90_s{seed}", "z9_cmp_eth14_e_q90", seed, None))
    queue, grid = [], ["cfg;точка;сид;надстройка"]
    for name, src, seed, trail in plan:
        c = copy.deepcopy(json.loads((cdir / f"{src}.json").read_text()))
        assert c["macross"].get("thr_mask_do_predict") is True, src
        assert c["freqai"]["model_training_parameters"].get("seed") == 42, src
        c["freqai"]["model_training_parameters"]["seed"] = seed
        if trail is not None:
            c["macross"]["runner_mode"] = "trailc"
            c["macross"]["runner_trail_atr"] = trail
        c["freqai"]["identifier"] = name
        c["bot_name"] = f"MACross-2H-{name}"
        if a.write:
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
        queue.append(f"ZEC\tm2h/{name}\t-\tXGBoostMultiMACross")
        grid.append(f"{name};{src};{seed};{TRAIL.get(trail, '—')}")
    if a.write:
        Path(a.queue).write_text("\n".join(queue) + "\n")
        Path(a.grid).write_text("\n".join(grid) + "\n")
    print(f"конфигов: {len(queue)} ({'записаны' if a.write else 'НЕ записаны'}), прогонов × 5 лет = {len(queue) * 5}")
    print("\n".join(queue))


if __name__ == "__main__":
    main()
