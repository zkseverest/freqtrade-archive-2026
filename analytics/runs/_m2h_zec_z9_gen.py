#!/usr/bin/env python3
"""Трек ZEC, батч z9 (решение пользователя 14.09.2026 «делай АБВГ») — всё на ИСПРАВЛЕННОМ стенде
(§27.12: `thr_mask_do_predict: true`, оркестратор WARMUP=6).

А  сравнение наборов вето по стопу: {sl14, slB14, ETH-14} × {n: без EmV, e: EmV прежний p0.40} × q {0.5…0.9};
   узлы, уже посчитанные в z8 (sl14 e q0.5/0.6/0.7, sl14 n q0.7/0.8, ETH-14 e q0.8, slB14 e q0.6), не дублируются → 23
В  сиды 44/46 для `e_sv_q50` (sl14 + EmV прежний p0.40, q0.5 — единственная точка z8 с мин PF > 1)            → 2
Г1 детектор в полосе флагов 13–32 %: новый p0.60 и прежний p0.50 × вето sl14 q 0.5/0.6/0.7                     → 6
Г2 гребень q: sl14 + EmV q 0.55/0.65; sl14 без EmV q 0.65/0.75                                                → 4
Г3 режим обучения на `e_sv_q50` и `n_sv_q70`: test_size 0 + embargo 24; events-only; mcw_frac 0.01           → 6
Г5 `pred_window` 50 на тех же двух точках (200 снято решением пользователя)                                    → 2
Итого 43 конфига × 5 лет = 215 прогонов. База `z1_zec_e520_s3_h36`, метка 48 ч, одна голова `sl`, gate slveto.

Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_z9_gen.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd
import yaml

MODEL = "XGBoostMultiMACross"
LABEL = 24
SETS = {"sl14": "/freqtrade/analytics/runs/feature_lab/20260911_115522_zec2h_e520_sl14_h24/selected_features.yaml",
        "slB14": "/freqtrade/analytics/runs/feature_lab/20260911_125804_zec2h_e520_slB14_h24/selected_features.yaml"}
ETH_SL = "/freqtrade/configs/pairs/d2fx_ctrl_s42.json"
EMV = {"o4": (0.40, "/freqtrade/user_data/configs/regime2h/ZEC_2h_A_d30_Em_volrank.csv"),
       "o5": (0.50, "/freqtrade/user_data/configs/regime2h/ZEC_2h_A_d30_Em_volrank.csv"),
       "n6": (0.60, "/freqtrade/user_data/configs/regime2h_zec/ZEC_2h_A_d30_Em_volrank.csv")}
Q5 = (0.5, 0.6, 0.7, 0.8, 0.9)
# узлы А, уже посчитанные в z8 (набор, ячейка, q)
IN_Z8 = {("sl14", "e", 0.5), ("sl14", "e", 0.6), ("sl14", "e", 0.7), ("sl14", "n", 0.7), ("sl14", "n", 0.8),
         ("eth14", "e", 0.8), ("slB14", "e", 0.6)}


def qc(x: float) -> str:
    return f"{int(round(x * 100)):02d}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--template", default="/freqtrade/configs/pairs/m2h/m2ret_dash_slv08.json")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    cdir, out = Path(a.configs), Path(a.out)
    tpl = json.loads(Path(a.template).read_text())
    base = json.loads((cdir / "z1_zec_e520_s3_h36.json").read_text())
    sets = {k: [f"%-{f}" for f in yaml.safe_load(Path(p).read_text())["features"]] for k, p in SETS.items()}
    sets["eth14"] = json.loads(Path(ETH_SL).read_text())["freqai"]["macross_head_cols"]["&-sl"]
    queue, rows = [], []

    def make(name: str, fset: str, q: float, emv: str | None, block: str, note: str,
             seed: int = 42, pred_window: int = 100, train: str | None = None) -> None:
        c = copy.deepcopy(tpl)
        c["exchange"]["pair_whitelist"] = base["exchange"]["pair_whitelist"]
        c["macross"] = copy.deepcopy(base["macross"])
        c["macross"].update({"gate": "slveto", "pred_quantile": q, "pred_window": pred_window,
                             "pred_min_events": 15, "feature_bars_scale": 2, "features_use_pair_cross": True,
                             "cost_frac": 0.0012, "label_bars": LABEL, "thr_mask_do_predict": True})
        if emv:
            p, csv = EMV[emv]
            c["macross"]["vol_state"] = {"enabled": True, "log_entries": False}
            c["macross"]["regime"] = {"enabled": True, "gate_p": p, "file": csv}     # soft: обучение на всех
        c["freqai"]["macross_heads"] = ["sl"]
        c["freqai"]["macross_head_cols"] = {"&-sl": sets[fset]}
        c["freqai"]["label_period_candles"] = LABEL
        c["freqai"]["feature_parameters"]["label_period_candles"] = LABEL
        c["freqai"]["model_training_parameters"]["seed"] = seed
        if train == "emb":        # §27.7 п.2: хвост окна — эмбарго вместо 15 % валидации
            c["freqai"]["data_split_parameters"] = {"test_size": 0, "shuffle": False}
            c["freqai"]["macross_embargo_bars"] = LABEL
        elif train == "evo":      # events-only: вес не-событийных баров 0
            c["freqai"]["macross_nonevent_weight"] = 0.0
        elif train == "mcw":      # min_child_weight как доля суммарного веса (§18 4h)
            c["freqai"]["macross_mcw_frac"] = 0.01
        c["freqai"]["identifier"] = name
        c["startup_candle_count"] = 2400
        c["bot_name"] = f"MACross-2H-{name}"
        if a.write:
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
        queue.append(f"ZEC\tm2h/{name}\t-\t{MODEL}")
        rows.append({"cfg": name, "блок": block, "набор": fset, "EmV": emv or "—", "q": q, "сид": seed,
                     "pred_window": pred_window, "обучение": train or "штатное", "примечание": note})

    # А — сравнение наборов вето
    for fset in ("sl14", "slB14", "eth14"):
        for cell, emv in (("n", None), ("e", "o4")):
            for q in Q5:
                if (fset, cell, q) in IN_Z8:
                    continue
                make(f"z9_cmp_{fset}_{cell}_q{qc(q)}", fset, q, emv, "А", "сравнение наборов")
    # В — сиды
    for s in (44, 46):
        make(f"z9_seed_e_sv_q50_s{s}", "sl14", 0.5, "o4", "В", "сид для e_sv_q50", seed=s)
    # Г1 — детектор в полосе
    for emv in ("n6", "o5"):
        for q in (0.5, 0.6, 0.7):
            make(f"z9_emv_{emv}_sv_q{qc(q)}", "sl14", q, emv, "Г1", "детектор в полосе 13–32 %")
    # Г2 — гребень q
    for q in (0.55, 0.65):
        make(f"z9_ridge_e_sv_q{qc(q)}", "sl14", q, "o4", "Г2", "гребень q, с EmV")
    for q in (0.65, 0.75):
        make(f"z9_ridge_n_sv_q{qc(q)}", "sl14", q, None, "Г2", "гребень q, без EmV")
    # Г3 — режим обучения; Г5 — pred_window 50
    for pt, q, emv in (("e50", 0.5, "o4"), ("n70", 0.7, None)):
        for tr in ("emb", "evo", "mcw"):
            make(f"z9_train_{pt}_{tr}", "sl14", q, emv, "Г3", f"режим обучения {tr}", train=tr)
        make(f"z9_pw50_{pt}", "sl14", q, emv, "Г5", "pred_window 50", pred_window=50)
    if a.write:
        (out / "run_queue_z9.tsv").write_text("\n".join(queue) + "\n")
        pd.DataFrame(rows).to_csv(out / "z9_grid.csv", index=False)
    print(f"конфигов: {len(queue)} ({'записаны' if a.write else 'НЕ записаны'}), прогонов × 5 лет = {len(queue) * 5}")
    print(pd.DataFrame(rows).groupby("блок").size().to_string())
    print("наборы:", {k: len(v) for k, v in sets.items()})


if __name__ == "__main__":
    main()
