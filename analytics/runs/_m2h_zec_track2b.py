#!/usr/bin/env python3
"""Трек ZEC, шаг 2 — часть (1): EmV-модификации на версии шага 1 без трейлов (задание пользователя).

База: `z1_zec_e520_s3_h36` (EMA 5/20, стоп 3 / тейк 6 ATR, барьер 36 свечей = 72 ч), контроль Σ IS 276, мин PF 0.60.

Детекторы:
  new — пересобран под эту базу (`configs/regime2h_zec/ZEC_2h_A_d30_Em_volrank.csv`, пул 524 сделки);
        доли флагов по IS-годам: p30 1.00, p40 0.99–1.00, p50 0.85–0.97, p60 0.23–0.43 → рабочие пороги ≥ 0.6
  old — прежний детектор ветки (`configs/regime2h/ZEC_2h_A_d30_Em_volrank.csv`, пул базы w10/50 2/6 hb72);
        доли флагов: p30 0.61–0.99, p40 0.30–0.82, p50 0.07–0.25 → рабочие пороги ≤ 0.5

Конфиги `z2e_zec_<детектор><порог>`: new {0.6, 0.65, 0.7, 0.75, 0.8} + old {0.3, 0.4, 0.5} = 8 × 6 лет = 48 прогонов.

Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_track2b.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd

NEW_P = (0.6, 0.65, 0.7, 0.75, 0.8)
OLD_P = (0.3, 0.4, 0.5)
NEW_CSV = "/freqtrade/user_data/configs/regime2h_zec/ZEC_2h_A_d30_Em_volrank.csv"
OLD_CSV = "/freqtrade/user_data/configs/regime2h/ZEC_2h_A_d30_Em_volrank.csv"


def main() -> None:
    ap = argparse.ArgumentParser(description="Трек ZEC шаг 2: EmV-модификации")
    ap.add_argument("--base", default="/freqtrade/configs/pairs/m2h/z1_zec_e520_s3_h36.json")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    base = json.loads(Path(args.base).read_text())
    cdir, out = Path(args.configs), Path(args.out)
    queue, rows = [], []
    for det, ps, csv in (("n", NEW_P, NEW_CSV), ("o", OLD_P, OLD_CSV)):
        for p in ps:
            c = copy.deepcopy(base)
            c["macross"].update({"vol_state": {"enabled": True, "log_entries": False},
                                 "regime": {"enabled": True, "gate_p": p, "file": csv}})
            name = f"z2e_zec_{det}{str(p).replace('0.', '')}"
            c["bot_name"] = f"MACross-2H-{name}"
            if args.write:
                (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"ZEC\tm2h/{name}\t-\tbase")
            rows.append({"cfg": name, "детектор": "новый (эта база)" if det == "n" else "прежний (w10/50)",
                         "порог p_bad": p})
    if args.write:
        (out / "run_queue_z2e.tsv").write_text("\n".join(queue) + "\n")
        pd.DataFrame(rows).to_csv(out / "z2e_grid.csv", index=False)
    print(f"конфигов: {len(queue)} ({'записаны' if args.write else 'НЕ записаны'}), прогонов × 6 лет = {len(queue) * 6}")
    print(pd.DataFrame(rows).to_string(index=False))


if __name__ == "__main__":
    main()
