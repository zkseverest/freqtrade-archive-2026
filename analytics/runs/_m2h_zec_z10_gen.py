#!/usr/bin/env python3
"""Трек ZEC, батч z10 — шаг 4 (решение пользователя 14.09.2026, п.2): «на лучших 10 комбинациях трейлик,
сайзинг, интракоридор». Исправленный стенд (thr_mask + WARMUP=6).

Десять базовых точек (исправленный стенд, §27.13/§27.15): 2 контроля без ML-порога + 4 без EmV + 4 с EmV:
  z8_z1_zec_e520_s3_h36     база без ML                 276 / 0.60   (Baseline, модель base)
  z8_z3_zec_emvo4_none      EmV прежний p0.40 без ML    378 / 0.82   (гейт none)
  z9_cmp_eth14_n_q80        ETH-14 вето q0.8            545 / 0.59   (максимум Σ, плацебо p99)
  z9_cmp_eth14_n_q70        ETH-14 вето q0.7            530 / 0.51
  z9_cmp_sl14_n_q50         sl14 вето q0.5              484 / 0.63
  z9_cmp_slB14_n_q70        slB14 вето q0.7             248 / 0.76   (лучший 2023 без EmV: −130)
  z8_z6_zec_e_sv_q50        sl14 вето q0.5 + EmV        417 / 1.04
  z8_z6_zec_e_sv_q70        sl14 вето q0.7 + EmV        461 / 0.77
  z9_cmp_sl14_e_q80         sl14 вето q0.8 + EmV        345 / 0.95
  z9_cmp_eth14_e_q90        ETH-14 вето q0.9 + EmV      387 / 0.89

Надстройки (по одной, без комбинаций; ключи — как в проверенных конфигах z2 / v2l / m2c):
  tr20  трейл по закрытиям 2.0 ATR   `runner_mode: trailc, runner_trail_atr: 2.0`   (§27.2: 194 / 0.79 на базе)
  tr25  трейл 2.5 ATR                                                                 (§27.2: 163 / 0.78, 2023 −67)
  w2    недельный сайзинг 1.75 / 0.5  `sizing.wtrend {up, down}`                     (гейт DASH §15.1)
  wa    недельный сайзинг 2.0 / 0.5
  i35m20 интракоридор откат 0.35 ATR / цель 2.0 ATR  `intra` + position_adjustment_enable
  i35m15 интракоридор 0.35 / 1.5
10 × 6 = 60 конфигов × 5 лет = 300 прогонов. Идентификаторы FreqAI новые (кэш предсказаний привязан к чанкам).

Запуск на VPS-2 (host python3): python3 analytics/runs/_m2h_zec_z10_gen.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

POINTS = [("z8_z1_zec_e520_s3_h36", "base"), ("z8_z3_zec_emvo4_none", "XGBoostMultiMACross"),
          ("z9_cmp_eth14_n_q80", "XGBoostMultiMACross"), ("z9_cmp_eth14_n_q70", "XGBoostMultiMACross"),
          ("z9_cmp_sl14_n_q50", "XGBoostMultiMACross"), ("z9_cmp_slB14_n_q70", "XGBoostMultiMACross"),
          ("z8_z6_zec_e_sv_q50", "XGBoostMultiMACross"), ("z8_z6_zec_e_sv_q70", "XGBoostMultiMACross"),
          ("z9_cmp_sl14_e_q80", "XGBoostMultiMACross"), ("z9_cmp_eth14_e_q90", "XGBoostMultiMACross")]
OVERLAYS = {
    "tr20": {"macross": {"runner_mode": "trailc", "runner_trail_atr": 2.0}},
    "tr25": {"macross": {"runner_mode": "trailc", "runner_trail_atr": 2.5}},
    "w2": {"macross": {"sizing": {"wtrend": {"up": 1.75, "down": 0.5}}}},
    "wa": {"macross": {"sizing": {"wtrend": {"up": 2.0, "down": 0.5}}}},
    "i35m20": {"macross": {"intra": {"enabled": True, "pullback_atr": 0.35, "target_atr": 2.0}}, "position_adjustment_enable": True},
    "i35m15": {"macross": {"intra": {"enabled": True, "pullback_atr": 0.35, "target_atr": 1.5}}, "position_adjustment_enable": True},
}


def short(src: str) -> str:
    """Короткое имя базовой точки для имени конфига."""
    return (src.replace("z8_z1_zec_e520_s3_h36", "base").replace("z8_z3_zec_emvo4_none", "emv")
               .replace("z9_cmp_", "").replace("z8_z6_zec_", "sl14_").replace("_sv_", "_"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--configs", default="/root/freqtrade-ai/configs/pairs/m2h")
    ap.add_argument("--queue", default="/root/freqtrade-ai/run_queue_z10.tsv")
    ap.add_argument("--grid", default="/root/freqtrade-ai/analytics/runs/m2h/zec_track/z10_grid.csv")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    cdir = Path(a.configs)
    queue, grid = [], ["cfg;точка;модель;надстройка"]
    for src, model in POINTS:
        base = json.loads((cdir / f"{src}.json").read_text())
        assert base.get("macross", {}).get("thr_mask_do_predict", model == "base") or model == "base"
        for ov, patch in OVERLAYS.items():
            c = copy.deepcopy(base)
            for k, v in patch.items():
                if isinstance(v, dict):
                    c.setdefault(k, {}).update(copy.deepcopy(v))
                else:
                    c[k] = v
            name = f"z10_{short(src)}_{ov}"
            if "freqai" in c:
                c["freqai"]["identifier"] = name
            c["bot_name"] = f"MACross-2H-{name}"
            if a.write:
                (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"ZEC\tm2h/{name}\t-\t{model}")
            grid.append(f"{name};{src};{model};{ov}")
    if a.write:
        Path(a.queue).write_text("\n".join(queue) + "\n")
        Path(a.grid).write_text("\n".join(grid) + "\n")
    print(f"конфигов: {len(queue)} ({'записаны' if a.write else 'НЕ записаны'}), прогонов × 5 лет = {len(queue) * 5}")
    print("\n".join(queue[:8]), "\n…")


if __name__ == "__main__":
    main()
