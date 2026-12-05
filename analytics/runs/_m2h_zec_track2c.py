#!/usr/bin/env python3
"""Трек ZEC, шаг 2 — часть (2): голова `slveto` на версии без трейлов, набор ETH-14,
свип квантиля порога и ГОРИЗОНТА МЕТКИ (метка головы короче тайм-барьера сделки).

База шага 1: EMA 5/20, стоп 3 / тейк 6 ATR. Тайм-барьеры из шага 1: 36 свечей (72 ч, лучшая по Σ),
24 (48 ч), 12 (24 ч). Метка головы задаётся флагом `macross.label_bars` (введён 09.09.2026; 0 = как
тайм-барьер). Набор признаков — ETH-14 (`&-sl` из `configs/pairs/d2fx_ctrl_s42.json`), пар-специфичный
набор — следующим прогоном после Feature Lab.

Конфиги `z2m_zec_<база>_<узел>`:
  h36: none · slveto q{0.6,0.8,0.9} × label {36, 24, 12}
  h24: none · slveto q0.8 × label {24, 12}
  h12: none · slveto q0.8 × label {12, 6}
Итого 16 конфигов × 4 IS-года = 64 ML-прогона. `identifier` = имя конфига (правило ветки).

Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_track2c.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd

MODEL = "XGBoostMultiMACross"
PLAN = {
    36: {"q": (0.6, 0.8, 0.9), "labels": {0.6: (36, 24), 0.8: (36, 24, 12), 0.9: (36, 24)}},
    24: {"q": (0.8,), "labels": {0.8: (24, 12)}},
    12: {"q": (0.8,), "labels": {0.8: (12, 6)}},
}


def main() -> None:
    ap = argparse.ArgumentParser(description="Трек ZEC шаг 2: slveto, набор ETH-14, свип label_bars")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--template", default="/freqtrade/configs/pairs/m2h/m2ret_dash_slv08.json")
    ap.add_argument("--eth-set", dest="eth_set", default="/freqtrade/configs/pairs/d2fx_ctrl_s42.json")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    cdir, out = Path(args.configs), Path(args.out)
    tpl = json.loads(Path(args.template).read_text())
    eth_sl = json.loads(Path(args.eth_set).read_text())["freqai"]["macross_head_cols"]["&-sl"]
    queue, rows = [], []

    def make(hb: int, code: str, gate: str, quantile: float, label_bars: int, desc: str) -> None:
        base = json.loads((cdir / f"z1_zec_e520_s3_h{hb}.json").read_text())
        c = copy.deepcopy(tpl)
        c["exchange"]["pair_whitelist"] = base["exchange"]["pair_whitelist"]
        c["macross"] = copy.deepcopy(base["macross"])
        c["macross"].update({"gate": gate, "pred_quantile": quantile, "pred_window": 100,
                             "pred_min_events": 15, "feature_bars_scale": 2,
                             "features_use_pair_cross": True, "cost_frac": 0.0012})
        if label_bars and label_bars != hb:
            c["macross"]["label_bars"] = label_bars
        c["freqai"]["macross_heads"] = ["sl"]
        c["freqai"]["macross_head_cols"] = {"&-sl": eth_sl}
        lp = label_bars or hb
        c["freqai"]["label_period_candles"] = lp
        c["freqai"]["feature_parameters"]["label_period_candles"] = lp
        name = f"z2m_zec_h{hb}_{code}"
        c["freqai"]["identifier"] = name
        c["startup_candle_count"] = 2400
        c["bot_name"] = f"MACross-2H-{name}"
        if args.write:
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
        queue.append(f"ZEC\tm2h/{name}\t-\t{MODEL}")
        rows.append({"cfg": name, "тайм-барьер, свечей": hb, "узел": desc, "метка, свечей": lp})

    for hb, plan in PLAN.items():
        make(hb, "none", "none", 0.8, hb, "контроль gate none")
        for q in plan["q"]:
            for lb in plan["labels"][q]:
                qc = str(q).replace("0.", "")
                make(hb, f"e{qc}l{lb}", "slveto", q, lb, f"slveto q{q}, ETH-14, метка {lb} свечей")
    if args.write:
        (out / "run_queue_z2m.tsv").write_text("\n".join(queue) + "\n")
        pd.DataFrame(rows).to_csv(out / "z2m_grid.csv", index=False)
    print(f"конфигов: {len(queue)} ({'записаны' if args.write else 'НЕ записаны'}), ML-прогонов × 4 года = {len(queue) * 4}")
    print(pd.DataFrame(rows).to_string(index=False))
    print(f"\nETH-набор: {len(eth_sl)} признаков")


if __name__ == "__main__":
    main()
