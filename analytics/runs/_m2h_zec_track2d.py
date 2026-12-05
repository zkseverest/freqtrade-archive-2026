#!/usr/bin/env python3
"""Трек ZEC, шаг 2 — задание пользователя 10.09.2026 (три части):

  (1) `slveto` ПОВЕРХ EmV: обучение только на крестах, разрешённых детектором
      (`regime.weight_mode: "hard"`, `weight_p` = порогу гейта → бары «плохого» состояния идут
      в обучение с весом 0), торговля тоже только на разрешённых. Две EmV-базы шага 2:
      новый детектор p0.70 (Σ 474 / мин PF 0.66) и прежний p0.40 (Σ 378 / мин PF 0.82).
  (2) `slveto` на ПАР-СПЕЦИФИЧНОМ наборе ZEC (Feature Lab 10.09: `zec2h_e520_own` — 22 признака,
      горизонт 72 ч; `zec2h_e520_own_h12` — 18 признаков, горизонт 24 ч), метки 72 / 48 / 24 ч, без EmV.
  (3) То же с EmV (обе базы), метки 72 / 48 / 24 ч.

База: `z1_zec_e520_s3_h36` (EMA 5/20, стоп 3 / тейк 6 ATR, барьер 36 свечей = 72 ч), сид 42.
Конфиги `z3_zec_*`; `identifier` = имя конфига.

Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_track2d.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd
import yaml

MODEL = "XGBoostMultiMACross"
LABELS = (36, 24, 12)                     # свечей 2h = 72 / 48 / 24 ч
EMV = {"n7": (0.70, "/freqtrade/user_data/configs/regime2h_zec/ZEC_2h_A_d30_Em_volrank.csv"),
       "o4": (0.40, "/freqtrade/user_data/configs/regime2h/ZEC_2h_A_d30_Em_volrank.csv")}


def load_own(path: str) -> list[str]:
    """Ядро признаков из selected_features.yaml Feature Lab → колонки с префиксом `%-`."""
    d = yaml.safe_load(Path(path).read_text())
    return [f"%-{f}" for f in d["features"]]


def main() -> None:
    ap = argparse.ArgumentParser(description="Трек ZEC: slveto × EmV × наборы признаков")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--template", default="/freqtrade/configs/pairs/m2h/m2ret_dash_slv08.json")
    ap.add_argument("--eth-set", dest="eth_set", default="/freqtrade/configs/pairs/d2fx_ctrl_s42.json")
    ap.add_argument("--own-h36", dest="own_h36",
                    default="/freqtrade/analytics/runs/feature_lab/20260910_120445_zec2h_e520_own/selected_features.yaml")
    ap.add_argument("--own-h12", dest="own_h12",
                    default="/freqtrade/analytics/runs/feature_lab/20260910_120512_zec2h_e520_own_h12/selected_features.yaml")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    cdir, out = Path(args.configs), Path(args.out)
    tpl = json.loads(Path(args.template).read_text())
    base = json.loads((cdir / "z1_zec_e520_s3_h36.json").read_text())
    sets = {"eth": json.loads(Path(args.eth_set).read_text())["freqai"]["macross_head_cols"]["&-sl"],
            "own": load_own(args.own_h36), "ownS": load_own(args.own_h12)}
    queue, rows = [], []

    def make(code: str, fset: str, label: int, gate: str = "slveto", q: float = 0.8,
             emv: str | None = None, hard: bool = True) -> None:
        c = copy.deepcopy(tpl)
        c["exchange"]["pair_whitelist"] = base["exchange"]["pair_whitelist"]
        c["macross"] = copy.deepcopy(base["macross"])
        c["macross"].update({"gate": gate, "pred_quantile": q, "pred_window": 100, "pred_min_events": 15,
                             "feature_bars_scale": 2, "features_use_pair_cross": True, "cost_frac": 0.0012})
        if label != 36:
            c["macross"]["label_bars"] = label
        if emv:
            p, csv = EMV[emv]
            c["macross"]["vol_state"] = {"enabled": True, "log_entries": False}
            c["macross"]["regime"] = {"enabled": True, "gate_p": p, "file": csv}
            if hard:                       # обучение только на крестах, разрешённых детектором
                c["macross"]["regime"].update({"weight_mode": "hard", "weight_p": p})
        c["freqai"]["macross_heads"] = ["sl"]
        c["freqai"]["macross_head_cols"] = {"&-sl": sets[fset]}
        c["freqai"]["label_period_candles"] = label
        c["freqai"]["feature_parameters"]["label_period_candles"] = label
        name = f"z3_zec_{code}"
        c["freqai"]["identifier"] = name
        c["startup_candle_count"] = 2400
        c["bot_name"] = f"MACross-2H-{name}"
        if args.write:
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
        queue.append(f"ZEC\tm2h/{name}\t-\t{MODEL}")
        rows.append({"cfg": name, "набор": {"eth": "ETH-14", "own": "свой h72 (22)", "ownS": "свой h24 (18)"}[fset],
                     "метка, ч": label * 2, "EmV": "—" if not emv else ("новый p0.70" if emv == "n7" else "прежний p0.40"),
                     "обучение": "все кресты" if not (emv and hard) else "только после EmV",
                     "гейт ML": "нет (контроль)" if gate == "none" else f"slveto q{q}"})

    # (1) ETH-набор поверх EmV: обучение только на разрешённых + контроли и сравнение без hard
    for emv in ("n7", "o4"):
        make(f"emv{emv}_none", "eth", 36, gate="none", emv=emv, hard=False)         # контроль: EmV без ML-вето
        for lb in LABELS:
            make(f"emv{emv}_eth_l{lb}_hard", "eth", lb, emv=emv, hard=True)
        make(f"emv{emv}_eth_l24_soft", "eth", 24, emv=emv, hard=False)               # то же без hard-веса
    # (2) свой набор, без EmV
    for lb in LABELS:
        make(f"own_l{lb}", "own", lb)
    make("ownS_l12", "ownS", 12)                                                     # набор под короткий горизонт
    # (3) свой набор + EmV (обучение только после EmV)
    for emv in ("n7", "o4"):
        for lb in LABELS:
            make(f"emv{emv}_own_l{lb}_hard", "own", lb, emv=emv, hard=True)
    if args.write:
        (out / "run_queue_z3.tsv").write_text("\n".join(queue) + "\n")
        pd.DataFrame(rows).to_csv(out / "z3_grid.csv", index=False)
    print(f"конфигов: {len(queue)} ({'записаны' if args.write else 'НЕ записаны'}), ML-прогонов × 4 года = {len(queue) * 4}")
    print(pd.DataFrame(rows).to_string(index=False))
    print(f"\nнаборы: ETH-14 {len(sets['eth'])}, свой h72 {len(sets['own'])}, свой h24 {len(sets['ownS'])}")


if __name__ == "__main__":
    main()
