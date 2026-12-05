#!/usr/bin/env python3
"""MACross-2H, батч z15 (решение пользователя 15.09.2026 «Запускай»): две конструкции ZEC, которые пользователь
берёт дальше, — сиды и сочетания с детектором состояния S.

  z15_sl14i_s44 / _s46          sl14 вето q0.5 (без EmV) + интра 0.35/2.0, сиды модели 44 / 46   (сид 42 = z10, 1094/0.69)
  z15_sl14i_S35_s42/_s44/_s46   то же + гейт детектора S 35 % (детектор сид 42, gate_ac35.csv), сиды модели 42/44/46
  z15_sl14_S35                  sl14 вето q0.5 + S 35 %, без интры
  z15_base_S35_d44 / _d46       база без ML + S 35 % с детектором на сидах 44 / 46 (gate_ac35_d44/d46.csv)
  z15_base_S35_i35m20           база + S 35 % (детектор сид 42) + интра 0.35/2.0
9 конфигов × 5 лет = 45 прогонов. Пороги гейтов — под 35 % флагов среди крестов 2022–2025 (как gate_ac35).
Запуск в docker (analytics → /freqtrade/analytics, configs → /freqtrade/configs, data → /freqtrade/data):
  python3 /freqtrade/analytics/runs/_m2h_zec_z15_gen.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

IS = (2022, 2023, 2024, 2025)
CONT = "/freqtrade/user_data/configs/regime2h_state"


def cross_mask(feather: str, dates: pd.Series) -> np.ndarray:
    for p in ("/freqtrade", "/freqtrade/analytics"):
        if p not in sys.path:
            sys.path.insert(0, p)
    from analytics.signals._ma_cross_core import cross_dir
    df = pd.read_feather(feather)
    df["date"] = pd.to_datetime(df["date"], utc=True).astype("datetime64[ns, UTC]")
    df = df[(df["date"] >= "2020-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
    cd = pd.DataFrame({"date": df["date"], "cross": (cross_dir(df, 5, 20, "ema").to_numpy(float) != 0)})
    return pd.DataFrame({"date": dates}).merge(cd, on="date", how="left")["cross"].fillna(False).to_numpy(bool)


def make_gate(det_csv: Path, feather: str, share: float, out: Path) -> str:
    c = pd.read_csv(det_csv); c["date"] = pd.to_datetime(c["date"], utc=True).astype("datetime64[ns, UTC]")
    p = c["regime_bad_prob"].to_numpy(float)
    m = np.isin(c["date"].dt.year.to_numpy(), IS) & np.isfinite(p) & cross_mask(feather, c["date"])
    thr = float(np.quantile(p[m], 1 - share))
    pd.DataFrame({"date": c["date"], "regime_bad_prob": np.where(np.isfinite(p), (p > thr).astype(float), np.nan)}).to_csv(out, index=False)
    return f"{out.name}: p>{thr:.3f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--detector", default="/freqtrade/analytics/runs/m2h/zec_state/detector")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--csv-dir", default="/freqtrade/configs/regime2h_state")
    ap.add_argument("--feather", default="/freqtrade/data/binance/futures/ZEC_USDT_USDT-2h-futures.feather")
    ap.add_argument("--queue-out", default="/freqtrade/analytics/runs/m2h/zec_track")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    det, cdir, csv_dir = Path(a.detector), Path(a.configs), Path(a.csv_dir)
    if a.write:
        for s in (44, 46):
            print(make_gate(det / f"ZEC_2h_S36_k20_ac_s{s}.csv", a.feather, 0.35, csv_dir / f"gate_ac35_d{s}.csv"))

    def with_gate(c: dict, csv: str) -> dict:
        c = copy.deepcopy(c)
        c.setdefault("macross", {})["regime"] = {"enabled": True, "gate_p": 0.5, "file": f"{CONT}/{csv}"}
        return c

    def with_seed(c: dict, seed: int) -> dict:
        c = copy.deepcopy(c)
        c["freqai"]["model_training_parameters"]["seed"] = seed
        return c

    def with_intra(c: dict) -> dict:
        c = copy.deepcopy(c)
        c["macross"]["intra"] = {"enabled": True, "pullback_atr": 0.35, "target_atr": 2.0}
        c["position_adjustment_enable"] = True
        return c

    load = lambda n: json.loads((cdir / f"{n}.json").read_text())  # noqa: E731
    sl14i = load("z10_sl14_n_q50_i35m20"); sl14 = load("z9_cmp_sl14_n_q50"); base = load("z8_z1_zec_e520_s3_h36")
    assert sl14i["freqai"]["model_training_parameters"].get("seed") == 42
    plan = [("z15_sl14i_s44", with_seed(sl14i, 44), "XGBoostMultiMACross"),
            ("z15_sl14i_s46", with_seed(sl14i, 46), "XGBoostMultiMACross"),
            ("z15_sl14i_S35_s42", with_gate(sl14i, "gate_ac35.csv"), "XGBoostMultiMACross"),
            ("z15_sl14i_S35_s44", with_gate(with_seed(sl14i, 44), "gate_ac35.csv"), "XGBoostMultiMACross"),
            ("z15_sl14i_S35_s46", with_gate(with_seed(sl14i, 46), "gate_ac35.csv"), "XGBoostMultiMACross"),
            ("z15_sl14_S35", with_gate(sl14, "gate_ac35.csv"), "XGBoostMultiMACross"),
            ("z15_base_S35_d44", with_gate(base, "gate_ac35_d44.csv"), "base"),
            ("z15_base_S35_d46", with_gate(base, "gate_ac35_d46.csv"), "base"),
            ("z15_base_S35_i35m20", with_intra(with_gate(base, "gate_ac35.csv")), "base")]
    queue, grid = [], ["cfg;описание"]
    for name, c, model in plan:
        if "freqai" in c:
            c["freqai"]["identifier"] = name
        c["bot_name"] = f"MACross-2H-{name}"
        if a.write:
            (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
        queue.append(f"ZEC\tm2h/{name}\t-\t{model}")
        grid.append(f"{name};{model}")
    if a.write:
        qd = Path(a.queue_out); qd.mkdir(parents=True, exist_ok=True)
        (qd / "run_queue_z15.tsv").write_text("\n".join(queue) + "\n")
        (qd / "z15_grid.csv").write_text("\n".join(grid) + "\n")
    print(f"конфигов {len(queue)} ({'записаны' if a.write else 'НЕ записаны'}), прогонов {len(queue) * 5}")


if __name__ == "__main__":
    main()
