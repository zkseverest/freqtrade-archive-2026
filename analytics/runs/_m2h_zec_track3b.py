#!/usr/bin/env python3
"""Трек ZEC, шаг 3б — ПЕРЕОТОБРАННЫЕ пар-специфичные наборы (решение пользователя 11.09.2026):
«ZEC наборы подбери заново и прогони также с EmV и без, 1 и 2 головы».

Наборы (Feature Lab 11.09, протокол 4h `sixp_*`; аудит §27.7 п.1):
  ZEC-sl14  под голову «стоп»: `ma_cross_stop_survival` mode margin, стоп 3 ATR, горизонт 24 = метке
  ZEC-tp15  под голову «тейк»: `ma_cross_quality` mode mfe, горизонт 24
  (прежние ZEC-22 / ZEC-21 §27.4–§27.6 были отобраны под R-исход / mfe на горизонте 36)

Ячейки: `n` — без EmV; `e` — EmV прежний p0.40, обучение на всех крестах (как e_own/e_eth §27.6,
для сопоставимости; про полосу флагов детектора — §27.7 п.4).

Блоки в каждой ячейке (28 конфигов):
  1 голова:  `sv`  slveto на ZEC-sl14, q {0.5, 0.6, 0.7, 0.8, 0.9}                     = 5
             `tp`  только тейк-голова (score lam 0) на ZEC-tp15, q {0.3, 0.5, 0.6, 0.7, 0.8} = 5
  2 головы:  `a2`  and2: q_tp {0.20, 0.35, 0.50} × q_sl {0.70, 0.85, 0.95}              = 9
             `sc`  score: lam {0.33, 0.5, 1.0} × q {0.3, 0.5, 0.7}                      = 9
                   (lam 0.33 — балансная по отношению частот sl/tp = 3.0, §27.7 п.3;
                    lam 0 — в блоке `tp`; сетка and2/score та же, что в z5 — сопоставимо)
Итого 56 конфигов × 5 лет = 280 прогонов. База `z1_zec_e520_s3_h36`, метка 48 ч, сид 42.

Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_track3b.py --sl <yaml> --tp <yaml> --write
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
EMV_O4 = (0.40, "/freqtrade/user_data/configs/regime2h/ZEC_2h_A_d30_Em_volrank.csv")
CELLS = [("n", False), ("e", True)]
SV_Q = (0.5, 0.6, 0.7, 0.8, 0.9)
TP_Q = (0.3, 0.5, 0.6, 0.7, 0.8)
AND2 = [(qt, qs) for qt in (0.20, 0.35, 0.50) for qs in (0.70, 0.85, 0.95)]
SCORE = [(lam, q) for lam in (0.33, 0.5, 1.0) for q in (0.30, 0.50, 0.70)]


def load_set(path: str) -> list[str]:
    """Ядро признаков из selected_features.yaml Feature Lab → колонки `%-`."""
    return [f"%-{f}" for f in yaml.safe_load(Path(path).read_text())["features"]]


def qcode(x: float) -> str:
    """0.35 → '35', 0.7 → '70', 0.33 → '33'."""
    return f"{int(round(x * 100)):02d}"


def main() -> None:
    ap = argparse.ArgumentParser(description="Трек ZEC, шаг 3б: переотобранные наборы, 1 и 2 головы, ±EmV")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--template", default="/freqtrade/configs/pairs/m2h/m2ret_dash_slv08.json")
    ap.add_argument("--sl", required=True, help="selected_features.yaml набора под стоп (ZEC-sl14)")
    ap.add_argument("--tp", required=True, help="selected_features.yaml набора под тейк (ZEC-tp15)")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--batch", default="z6",
                    help="префикс батча: z6 — наборы протокола 4h (mfe/margin), z7 — барьерные (tp_first/sl_first)")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    cdir, out = Path(args.configs), Path(args.out)
    tpl = json.loads(Path(args.template).read_text())
    base = json.loads((cdir / "z1_zec_e520_s3_h36.json").read_text())
    sets = {"sl": load_set(args.sl), "tp": load_set(args.tp)}
    queue, rows = [], []

    def make(cell: str, emv: bool, block: str, code: str, heads: list[str], gate: str, extra: dict) -> None:
        """Один конфиг: головы из `heads` на своих наборах + гейт + ±EmV."""
        c = copy.deepcopy(tpl)
        c["exchange"]["pair_whitelist"] = base["exchange"]["pair_whitelist"]
        c["macross"] = copy.deepcopy(base["macross"])
        c["macross"].update({"gate": gate, "pred_window": 100, "pred_min_events": 15,
                             "feature_bars_scale": 2, "features_use_pair_cross": True,
                             "cost_frac": 0.0012, "label_bars": LABEL})
        c["macross"].update(extra)
        if emv:
            p, csv = EMV_O4
            c["macross"]["vol_state"] = {"enabled": True, "log_entries": False}
            c["macross"]["regime"] = {"enabled": True, "gate_p": p, "file": csv}   # soft: обучение на всех
        c["freqai"]["macross_heads"] = heads
        c["freqai"]["macross_head_cols"] = {f"&-{h}": sets[h] for h in heads}
        c["freqai"]["label_period_candles"] = LABEL
        c["freqai"]["feature_parameters"]["label_period_candles"] = LABEL
        name = f"{args.batch}_zec_{cell}_{block}_{code}"
        c["freqai"]["identifier"] = name
        c["startup_candle_count"] = 2400
        c["bot_name"] = f"MACross-2H-{name}"
        if args.write:
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
        queue.append(f"ZEC\tm2h/{name}\t-\t{MODEL}")
        rows.append({"cfg": name, "ячейка": cell, "EmV": "прежний p0.40" if emv else "—",
                     "голов": len(heads), "блок": block, "гейт": gate,
                     "q / q_tp": extra.get("pred_quantile"), "q_sl": extra.get("pred_quantile_2", "—"),
                     "lam": extra.get("score_lam", "—")})

    for cell, emv in CELLS:
        for q in SV_Q:                                   # 1 голова: вето по стопу
            make(cell, emv, "sv", f"q{qcode(q)}", ["sl"], "slveto", {"pred_quantile": q})
        for q in TP_Q:                                   # 1 голова: только тейк (lam 0)
            make(cell, emv, "tp", f"q{qcode(q)}", ["tp", "sl"], "score",
                 {"pred_quantile": q, "score_lam": 0.0})
        for qt, qs in AND2:                              # 2 головы: and2
            make(cell, emv, "a2", f"t{qcode(qt)}s{qcode(qs)}", ["tp", "sl"], "and2",
                 {"pred_quantile": qt, "pred_quantile_2": qs})
        for lam, q in SCORE:                             # 2 головы: score
            make(cell, emv, "sc", f"L{qcode(lam)}q{qcode(q)}", ["tp", "sl"], "score",
                 {"pred_quantile": q, "score_lam": lam})
    if args.write:
        (out / f"run_queue_{args.batch}.tsv").write_text("\n".join(queue) + "\n")
        pd.DataFrame(rows).to_csv(out / f"{args.batch}_grid.csv", index=False)
    print(f"конфигов: {len(queue)} ({'записаны' if args.write else 'НЕ записаны'}), прогонов × 5 лет = {len(queue) * 5}")
    print(f"наборы: sl {len(sets['sl'])}, tp {len(sets['tp'])}, общих {len(set(sets['sl']) & set(sets['tp']))}")
    print(pd.DataFrame(rows).groupby(["ячейка", "блок"]).size().to_string())


if __name__ == "__main__":
    main()
