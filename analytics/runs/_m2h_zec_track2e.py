#!/usr/bin/env python3
"""Трек ZEC — money-прогоны со СВИПОМ ПОРОГА вето (задание пользователя 10.09.2026).

Порог = `macross.pred_quantile`: доля сигналов, отсекаемых головой `slveto` (q0.9 ≈ 10 % отсева,
q0.5 ≈ 50 %). В §27.3–§27.4 везде стоял q0.8; здесь по каждой опорной точке трёх групп
прогоняется сетка **q {0.5, 0.6, 0.7, 0.9}** (q0.8 уже посчитан).

Опорные точки (база `z1_zec_e520_s3_h36`: EMA 5/20, стоп 3 / тейк 6 ATR, барьер 72 ч):
  A  EmV прежний p0.40 + ETH-14, метка 48 ч, обучение на всех  — q0.8: Σ 514 / мин PF 0.89 (лучшая полная)
  B  EmV прежний p0.40 + ETH-14, метка 72 ч, обучение на всех  — q0.8 добавляется здесь же
  C  EmV новый p0.70 + ETH-14, метка 48 ч, обучение на всех    — q0.8: Σ 144 / 0.51
  D  свой набор h72 (22), метка 48 ч, без EmV                  — q0.8: Σ 323 / 0.56
  E  свой набор h72 (22), метка 72 ч, без EmV                  — q0.8: Σ 75 / 0.62
  F  EmV новый p0.70 + свой h72, метка 48 ч, обучение после EmV — q0.8: Σ 410 / 0.41
  G  EmV новый p0.70 + свой h72, метка 48 ч, обучение на всех   — q0.8 добавляется здесь же

Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_track2e.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd
import yaml

MODEL = "XGBoostMultiMACross"
QS = (0.5, 0.6, 0.7, 0.9)
EMV = {"n7": (0.70, "/freqtrade/user_data/configs/regime2h_zec/ZEC_2h_A_d30_Em_volrank.csv"),
       "o4": (0.40, "/freqtrade/user_data/configs/regime2h/ZEC_2h_A_d30_Em_volrank.csv")}
# точка: (код, набор, метка, EmV, hard, добавить ли q0.8)
POINTS = [
    ("A_emvo4_eth_l24", "eth", 24, "o4", False, False),
    ("B_emvo4_eth_l36", "eth", 36, "o4", False, True),
    ("C_emvn7_eth_l24", "eth", 24, "n7", False, False),
    ("D_own_l24", "own", 24, None, False, False),
    ("E_own_l36", "own", 36, None, False, False),
    ("F_emvn7_own_l24_hard", "own", 24, "n7", True, False),
    ("G_emvn7_own_l24_soft", "own", 24, "n7", False, True),
]


def load_own(path: str) -> list[str]:
    return [f"%-{f}" for f in yaml.safe_load(Path(path).read_text())["features"]]


def main() -> None:
    ap = argparse.ArgumentParser(description="Трек ZEC: свип порога вето")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--template", default="/freqtrade/configs/pairs/m2h/m2ret_dash_slv08.json")
    ap.add_argument("--eth-set", dest="eth_set", default="/freqtrade/configs/pairs/d2fx_ctrl_s42.json")
    ap.add_argument("--own", default="/freqtrade/analytics/runs/feature_lab/20260910_120445_zec2h_e520_own/selected_features.yaml")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    cdir, out = Path(args.configs), Path(args.out)
    tpl = json.loads(Path(args.template).read_text())
    base = json.loads((cdir / "z1_zec_e520_s3_h36.json").read_text())
    sets = {"eth": json.loads(Path(args.eth_set).read_text())["freqai"]["macross_head_cols"]["&-sl"],
            "own": load_own(args.own)}
    queue, rows = [], []
    for code, fset, label, emv, hard, add08 in POINTS:
        for q in (QS + ((0.8,) if add08 else ())):
            c = copy.deepcopy(tpl)
            c["exchange"]["pair_whitelist"] = base["exchange"]["pair_whitelist"]
            c["macross"] = copy.deepcopy(base["macross"])
            c["macross"].update({"gate": "slveto", "pred_quantile": q, "pred_window": 100,
                                 "pred_min_events": 15, "feature_bars_scale": 2,
                                 "features_use_pair_cross": True, "cost_frac": 0.0012})
            if label != 36:
                c["macross"]["label_bars"] = label
            if emv:
                p, csv = EMV[emv]
                c["macross"]["vol_state"] = {"enabled": True, "log_entries": False}
                c["macross"]["regime"] = {"enabled": True, "gate_p": p, "file": csv}
                if hard:
                    c["macross"]["regime"].update({"weight_mode": "hard", "weight_p": p})
            c["freqai"]["macross_heads"] = ["sl"]
            c["freqai"]["macross_head_cols"] = {"&-sl": sets[fset]}
            c["freqai"]["label_period_candles"] = label
            c["freqai"]["feature_parameters"]["label_period_candles"] = label
            name = f"z4_zec_{code}_q{str(q).replace('0.', '')}"
            c["freqai"]["identifier"] = name
            c["startup_candle_count"] = 2400
            c["bot_name"] = f"MACross-2H-{name}"
            if args.write:
                (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"ZEC\tm2h/{name}\t-\t{MODEL}")
            rows.append({"cfg": name, "точка": code[0], "набор": "ETH-14" if fset == "eth" else "свой h72 (22)",
                         "метка, ч": label * 2, "порог q": q,
                         "EmV": "—" if not emv else ("новый p0.70" if emv == "n7" else "прежний p0.40"),
                         "обучение": "только после EmV" if (emv and hard) else "все кресты"})
    if args.write:
        (out / "run_queue_z4.tsv").write_text("\n".join(queue) + "\n")
        pd.DataFrame(rows).to_csv(out / "z4_grid.csv", index=False)
    print(f"конфигов: {len(queue)} ({'записаны' if args.write else 'НЕ записаны'}), прогонов × 5 лет = {len(queue) * 5}")
    print(pd.DataFrame(rows).to_string(index=False))


if __name__ == "__main__":
    main()
