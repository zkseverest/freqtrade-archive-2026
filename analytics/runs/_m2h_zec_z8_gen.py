#!/usr/bin/env python3
"""Трек ZEC, батч z8 — пересчёт карты устойчивости на ИСПРАВЛЕННОМ стенде (§27.12, решение
пользователя 14.09.2026): маска `thr_mask_do_predict` + прогрев WARMUP=6 месяцев с `trade_from`.

Копирует исходные конфиги карты (§27.11 п.3) в `z8_<исходное имя>.json`, ставит
`macross.thr_mask_do_predict = true` и новый `freqai.identifier` (кэш предсказаний старых
идентификаторов привязан к прежним 7-дневным границам чанков — с прогревом они сдвигаются).
Контроли без ML-порога (база Baseline, EmV-only gate none) тоже идут через прогрев — это
функциональная проверка `trade_from`: их годовые числа обязаны совпасть с z1 / z3.

Запуск на VPS-2 (host python3, без pandas): python3 analytics/runs/_m2h_zec_z8_gen.py --write
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

# (исходный конфиг, модель в очереди, роль)
MAP = [
    ("z6_zec_e_sv_q50", "XGBoostMultiMACross", "A гейт: EmV + вето sl14 q0.5"),
    ("z6_zec_e_sv_q60", "XGBoostMultiMACross", "A гейт: EmV + вето sl14 q0.6"),
    ("z6_zec_e_sv_q70", "XGBoostMultiMACross", "A сосед: EmV + вето sl14 q0.7"),
    ("z6_zec_n_sv_q70", "XGBoostMultiMACross", "B без EmV: вето sl14 q0.7"),
    ("z6_zec_n_sv_q80", "XGBoostMultiMACross", "B сосед: вето sl14 q0.8"),
    ("z6_zec_n_a2_t20s70", "XGBoostMultiMACross", "C две головы без EmV: and2 0.20/0.70"),
    ("z7_zec_e_sc_L33q30", "XGBoostMultiMACross", "D барьерные наборы + EmV: score 0.33/0.3"),
    ("z7_zec_e_sv_q60", "XGBoostMultiMACross", "D барьерные: EmV + вето slB14 q0.6"),
    ("z3_zec_emvo4_eth_l24_soft", "XGBoostMultiMACross", "E якорь ETH-14 + EmV, вето q0.8"),
    ("z3_zec_emvo4_none", "XGBoostMultiMACross", "контроль: EmV без ML-гейта (проверка trade_from)"),
    ("z1_zec_e520_s3_h36", "base", "контроль: база без ML (проверка trade_from)"),
]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--configs", default="/root/freqtrade-ai/configs/pairs/m2h")
    ap.add_argument("--queue", default="/root/freqtrade-ai/run_queue_z8.tsv")
    ap.add_argument("--grid", default="/root/freqtrade-ai/analytics/runs/m2h/zec_track/z8_grid.csv")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    cdir = Path(a.configs)
    queue, grid = [], ["cfg,источник,модель,роль"]
    for src, model, role in MAP:
        c = json.loads((cdir / f"{src}.json").read_text())
        name = f"z8_{src}"
        c.setdefault("macross", {})["thr_mask_do_predict"] = True
        if "freqai" in c:
            c["freqai"]["identifier"] = name
        c["bot_name"] = f"MACross-2H-{name}"
        if a.write:
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
        queue.append(f"ZEC\tm2h/{name}\t-\t{model}")
        grid.append(f"{name},{src},{model},{role}")
    if a.write:
        Path(a.queue).write_text("\n".join(queue) + "\n")
        Path(a.grid).write_text("\n".join(grid) + "\n")
    print(f"конфигов: {len(queue)} ({'записаны' if a.write else 'НЕ записаны'}), прогонов × 5 лет = {len(queue) * 5}")
    print("\n".join(queue))


if __name__ == "__main__":
    main()
