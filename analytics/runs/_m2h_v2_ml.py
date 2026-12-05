"""
Фабрика MACross-2H v2 — линейка L6 (ML, FreqAI): конфиги на базе-чемпионе пары.

На пару 4 конфига (× IS-годы 2022–2025, сид 42):
  none   — контроль: тот же движок, gate none (паритет со стендом базы; плацебо по kept считается от него)
  slvA   — slveto q0.8, набор A: «свой» (macross_head_cols из m2ret_<пара>_slv08.json, если есть —
           DASH/SOL/XLM/AVAX §19.1), иначе все признаки трёх блоков (74)
  slvE   — slveto q0.8, набор ETH-14 (голова &-sl из 4h-конфига d2fx_ctrl_s42.json, weights-14)
  scA    — score λ1.0 q0.25, набор A (головы tp+sl: из m2ret_<пара>_sc10q25.json или все признаки)
Движок 2h с окнами под ТФ: `feature_bars_scale` 2, `pred_window` 100 (бриф v2 L6); identifier = имя конфига.
Шаблон freqai-секции — m2ret_dash_slv08.json (обучение 365/7, вес ×30, блоки geometry/ext/context).

ЗАПУСК (VPS-2, docker; analytics и configs примонтированы)
  python3 analytics/runs/_m2h_v2_ml.py --pairs all --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import pandas as pd

MODEL = "XGBoostMultiMACross"


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H v2: конфиги линейки L6 (ML)")
    ap.add_argument("--champions", default="/freqtrade/analytics/runs/m2h/v2_lines/v2_champions.csv")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--template", default="/freqtrade/configs/pairs/m2h/m2ret_dash_slv08.json")
    ap.add_argument("--eth-set", dest="eth_set", default="/freqtrade/configs/pairs/d2fx_ctrl_s42.json")
    ap.add_argument("--pairs", default="all")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/v2_lines")
    ap.add_argument("--write", action="store_true")
    args = ap.parse_args()
    cdir, out = Path(args.configs), Path(args.out)
    champs = pd.read_csv(args.champions)
    champs = champs[champs.champion != "—"]
    if args.pairs != "all":
        champs = champs[champs.pair.isin([p.strip().upper() for p in args.pairs.split(",")])]
    tpl = json.loads(Path(args.template).read_text())
    eth_sl = json.loads(Path(args.eth_set).read_text())["freqai"]["macross_head_cols"]["&-sl"]

    rows, queue = [], []
    for _, r in champs.iterrows():
        pair = r.pair
        base = json.loads((cdir / f"{r.champion}.json").read_text())
        own_sl = cdir / f"m2ret_{pair.lower()}_slv08.json"
        own_sc = cdir / f"m2ret_{pair.lower()}_sc10q25.json"
        cols_sl = json.loads(own_sl.read_text())["freqai"]["macross_head_cols"] if own_sl.exists() else None
        cols_sc = json.loads(own_sc.read_text())["freqai"]["macross_head_cols"] if own_sc.exists() else None

        def make(code: str, gate: str, heads: list[str], head_cols: dict | None, quantile: float) -> None:
            c = copy.deepcopy(tpl)
            c["exchange"]["pair_whitelist"] = base["exchange"]["pair_whitelist"]
            c["macross"] = copy.deepcopy(base["macross"])
            c["macross"].update({"gate": gate, "pred_quantile": quantile, "pred_window": 100,
                                 "pred_min_events": 15, "feature_bars_scale": 2, "features_use_pair_cross": True,
                                 "cost_frac": 0.0012})
            if gate == "score":
                c["macross"]["score_lambda"] = 1.0
            c["freqai"]["macross_heads"] = heads
            c["freqai"]["label_period_candles"] = int(base["macross"]["max_bars"])
            c["freqai"]["feature_parameters"]["label_period_candles"] = int(base["macross"]["max_bars"])
            if head_cols:
                c["freqai"]["macross_head_cols"] = {k: v for k, v in head_cols.items() if k in {f"&-{h}" for h in heads}}
            else:
                c["freqai"].pop("macross_head_cols", None)
            name = f"v2m_{pair.lower()}_{code}"
            c["freqai"]["identifier"] = name
            c["startup_candle_count"] = 2400
            c["bot_name"] = f"MACross-2H-{name}"
            if args.write:
                (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"{pair}\tm2h/{name}\t-\t{MODEL}")

        make("none", "none", ["sl"], cols_sl, 0.8)
        make("slvA", "slveto", ["sl"], cols_sl, 0.8)
        make("slvE", "slveto", ["sl"], {"&-sl": eth_sl}, 0.8)
        make("scA", "score", ["tp", "sl"], cols_sc, 0.25)
        rows.append({"pair": pair, "champion": r.champion, "setA": "свой" if cols_sl else "все блоки (74)",
                     "setA_score": "свой" if cols_sc else "все блоки"})
    (out / "run_queue_v2m.tsv").write_text("\n".join(queue) + "\n")
    s = pd.DataFrame(rows)
    s.to_csv(out / "v2_ml_sets.csv", index=False)
    pd.set_option("display.width", 200)
    print(s.to_string(index=False))
    print(f"\nML-конфигов: {len(queue)} ({'записаны' if args.write else 'НЕ записаны'}); очередь {out}/run_queue_v2m.tsv; "
          f"ETH-14 = {len(eth_sl)} признаков")


if __name__ == "__main__":
    main()
