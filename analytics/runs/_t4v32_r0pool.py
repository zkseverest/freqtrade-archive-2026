#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 §14.2 (v3.2) — сверка прогнозов движка с прогнозами стенда `_t4v31_op_engine.py` для варианта «пул» (R0 стенда умеет
только головы со списком `macross_head_cols`; этот скрипт логику стенда не трогает). Движок — непрерывный прогон (40 окон с 2023-07-01, сид 42),
голова `&-tp` на всём X; стенд — `wfe_pred_tp24_pool_<узел>.csv` (тот же узел, сид 42, 40 окон с 2023-07-01). ρ / Пирсон / max|Δ| по годам на крестах.
Запуск (docker VPS-2): python _t4v32_r0pool.py <identifier движка> <csv стенда> <выход json>
"""
from __future__ import annotations

import glob
import json
import sys

import numpy as np
import pandas as pd
from scipy.stats import spearmanr


def engine_predictions(engine_id: str, head: str = "&-tp") -> pd.DataFrame:
    """Склейка `backtesting_predictions/*_prediction.feather` движка (дубли по date — последнее окно)."""
    fs = sorted(glob.glob(f"/freqtrade/models/{engine_id}/backtesting_predictions/*_prediction.feather"))
    if not fs:
        raise SystemExit(f"нет прогнозов движка {engine_id}")
    d = pd.concat([pd.read_feather(x)[["date", head, "do_predict"]] for x in fs])
    d["date"] = pd.to_datetime(d["date"], utc=True)
    return d.drop_duplicates("date", keep="last").set_index("date").sort_index()


def main() -> None:
    eng_id, stand_csv, out = sys.argv[1], sys.argv[2], sys.argv[3]
    s = pd.read_csv(stand_csv, index_col=0)["pred"]
    s.index = pd.to_datetime(s.index, utc=True)
    e = engine_predictions(eng_id).reindex(s.index)
    ok = (e["&-tp"].notna() & (e["do_predict"] == 1)).to_numpy()
    res: dict = {"engine_id": eng_id, "n_cross": int(len(s)), "n_common": int(ok.sum()), "by_year": {}}
    for y in (2023, 2024, 2025, 2026):
        m = ok & np.asarray(s.index.year == y)
        if m.sum() < 10:
            continue
        a, b = s.to_numpy(float)[m], e["&-tp"].to_numpy(float)[m]
        res["by_year"][str(y)] = {"n": int(m.sum()), "rho": round(float(spearmanr(a, b)[0]), 4),
                                  "pearson": round(float(np.corrcoef(a, b)[0, 1]), 4), "max_abs_diff": round(float(np.max(np.abs(a - b))), 5)}
    json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
    print(f"R0 пул {eng_id}: крестов {len(s)}, общих {int(ok.sum())}; " + "; ".join(
        f"{k}: ρ {v['rho']:+.3f} (Пирсон {v['pearson']:+.3f}, max|Δ| {v['max_abs_diff']}, n {v['n']})" for k, v in res["by_year"].items()))


if __name__ == "__main__":
    main()
