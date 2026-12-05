#!/usr/bin/env python3
"""MACross-2H §27.19, этап 5 — батч z12: детектор состояния S (боковик) как гейт `macross.regime` на 4 точках.

Точки (исправленный стенд, сид 42): база без ML (z8_z1), EmV без ML (z8_z3), ETH-14 вето q0.8 (z9_cmp_eth14_n_q80),
ETH-14 q0.9 + EmV + трейл 2.0 (z10_eth14_e_q90_tr20). Варианты на точку: 3 порога детектора (доли флагов ≈ 15/25/35 %)
+ 3 плацебо (случайные флаги той же доли по годам) при среднем пороге. Для точек с EmV — объединённый CSV
(флаг S ИЛИ EmV p > 0.40), gate_p 0.5 (CSV бинарные). Движок без правок: секция `macross.regime {file, gate_p}`.
4 × 6 = 24 конфига × 5 лет = 120 прогонов. Идентификаторы FreqAI новые.
Запуск на VPS-2 (host python3): python3 analytics/runs/_m2h_zec_z12_gen.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
import shutil
from pathlib import Path

POINTS = [("z8_z1_zec_e520_s3_h36", "base", "base", False), ("z8_z3_zec_emvo4_none", "emv", "XGBoostMultiMACross", True),
          ("z9_cmp_eth14_n_q80", "eth14_n_q80", "XGBoostMultiMACross", False),
          ("z10_eth14_e_q90_tr20", "eth14_e_q90_tr20", "XGBoostMultiMACross", True)]
CSV_DIR_HOST = "/root/freqtrade-ai/configs/regime2h_state"
CSV_DIR_CONT = "/freqtrade/user_data/configs/regime2h_state"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--detector", default="/root/freqtrade-ai/analytics/runs/m2h/zec_state/detector")
    ap.add_argument("--configs", default="/root/freqtrade-ai/configs/pairs/m2h")
    ap.add_argument("--queue", default="/root/freqtrade-ai/run_queue_z12.tsv")
    ap.add_argument("--grid", default="/root/freqtrade-ai/analytics/runs/m2h/zec_track/z12_grid.csv")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    det = Path(a.detector)
    meta = json.load(open(next(det.glob("*_meta.json"))))
    stem, thr = meta["stem"], meta["thresholds"]                  # {"0.15": p, "0.25": p, "0.35": p}
    tags = {s: f"thr{int(round(p * 1000)):03d}" for s, p in thr.items()}
    mid = sorted(thr.keys())[1]
    cdir = Path(a.configs)
    if a.write:
        Path(CSV_DIR_HOST).mkdir(parents=True, exist_ok=True)
        for f in meta["files"] + [f"{stem}.csv"]:
            shutil.copy(det / f, Path(CSV_DIR_HOST) / f)
    queue, grid = [], ["cfg;точка;вариант;доля;csv"]
    for src, short, model, has_emv in POINTS:
        base = json.loads((cdir / f"{src}.json").read_text())
        variants = [(f"s{int(float(s) * 100)}", f"{stem}_{tags[s]}{'_emv' if has_emv else ''}.csv", s) for s in sorted(thr.keys())]
        variants += [(f"pl{k}", f"{stem}_{tags[mid]}_placebo{k}{'_emv' if has_emv else ''}.csv", mid) for k in (1, 2, 3)]
        for vname, csv, share in variants:
            c = copy.deepcopy(base)
            c.setdefault("macross", {})["regime"] = {"enabled": True, "gate_p": 0.5, "file": f"{CSV_DIR_CONT}/{csv}"}
            name = f"z12_{short}_{vname}"
            if "freqai" in c:
                c["freqai"]["identifier"] = name
            c["bot_name"] = f"MACross-2H-{name}"
            if a.write:
                (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"ZEC\tm2h/{name}\t-\t{model}")
            grid.append(f"{name};{src};{vname};{share};{csv}")
    if a.write:
        Path(a.queue).write_text("\n".join(queue) + "\n")
        Path(a.grid).parent.mkdir(parents=True, exist_ok=True)
        Path(a.grid).write_text("\n".join(grid) + "\n")
    print(f"конфигов: {len(queue)} ({'записаны' if a.write else 'НЕ записаны'}), прогонов × 5 лет = {len(queue) * 5}; пороги {thr}")
    print("\n".join(queue[:6]), "\n…")


if __name__ == "__main__":
    main()
