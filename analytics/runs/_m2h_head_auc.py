#!/usr/bin/env python3
"""
Диагностика стоп-головы (17.09.2026, §29.5): есть ли у предсказаний `&-sl` ранжирующая сила ВНЕ обучения.

Берёт сохранённые предсказания бэктеста FreqAI (`models/<identifier>/backtesting_predictions/*_prediction.feather`,
колонки date, &-sl, do_predict), считает реализованную метку головы тем же кодом движка (`_build_heads` → sl/tp/to,
`set_freqai_targets` → исход в R) и на барах креста с do_predict = 1 выдаёт:
  • AUC(предсказание &-sl → стоп раньше тейка) по годам и всего, с бутстрэп-CI95;
  • Spearman(предсказание, исход R) и (предсказание, исход в долях цены — деньги);
  • таблицу по квинтилям предсказания: доля стопов, средний R, средний исход в % цены, число крестов.
Запуск (docker на VPS-2):
  docker run --rm -v .../analytics:/freqtrade/analytics -v .../strategies_macross2h:/freqtrade/user_data/strategies_macross2h
    -v .../data:/freqtrade/data -v .../models:/freqtrade/models -v .../configs:/freqtrade/configs
    -e PYTHONPATH=/freqtrade/analytics:/freqtrade --entrypoint python IMG /freqtrade/analytics/runs/_m2h_head_auc.py
    --identifier diag_iota_sv50 --config /freqtrade/configs/pairs/m2h/diag_iota_sv50.json
"""
from __future__ import annotations

import argparse
import glob
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd


def auc(score: np.ndarray, y: np.ndarray) -> float:
    """AUC через ранги (эквивалент Манна–Уитни); y ∈ {0,1}."""
    from scipy.stats import rankdata
    pos, neg = y == 1, y == 0
    if pos.sum() == 0 or neg.sum() == 0:
        return float("nan")
    r = rankdata(score)
    return float((r[pos].sum() - pos.sum() * (pos.sum() + 1) / 2) / (pos.sum() * neg.sum()))


def boot_ci(score: np.ndarray, y: np.ndarray, n: int = 500, seed: int = 0) -> tuple[float, float]:
    rng = np.random.default_rng(seed)
    vals = []
    for _ in range(n):
        i = rng.integers(0, len(y), len(y))
        vals.append(auc(score[i], y[i]))
    return float(np.nanpercentile(vals, 2.5)), float(np.nanpercentile(vals, 97.5))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--identifier", required=True)
    ap.add_argument("--config", required=True)
    ap.add_argument("--models", default="/freqtrade/models")
    ap.add_argument("--data-dir", default="/freqtrade/data/binance/futures")
    ap.add_argument("--strat-dir", default="/freqtrade/user_data/strategies_macross2h")
    a = ap.parse_args()
    cfg = json.loads(Path(a.config).read_text())
    m = cfg["macross"]
    pair = cfg["exchange"]["pair_whitelist"][0]
    stem = pair.replace("/", "_").replace(":", "_")
    tf = cfg.get("timeframe", "2h")

    files = sorted(glob.glob(f"{a.models}/{a.identifier}/backtesting_predictions/*_prediction.feather"))
    if not files:
        print("нет предсказаний:", a.identifier); sys.exit(2)
    pred = pd.concat([pd.read_feather(f) for f in files]).drop_duplicates("date").sort_values("date")
    pred["date"] = pd.to_datetime(pred["date"], utc=True)
    col = "&-sl" if "&-sl" in pred.columns else [c for c in pred.columns if c.startswith("&-") and not c.endswith(("_mean", "_std"))][0]

    df = pd.read_feather(Path(a.data_dir) / f"{stem}-{tf}-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.sort_values("date").reset_index(drop=True)

    sys.path.insert(0, a.strat_dir)
    from MACrossFreqAI_2h import MACrossFreqAI_2h
    from signals._ma_cross_core import cross_dir, atr as ma_atr
    obj = MACrossFreqAI_2h.__new__(MACrossFreqAI_2h)
    obj.config = {"macross": {k: m[k] for k in m if k in ("short", "long", "kind", "cost_frac", "label_bars", "max_bars", "target")},
                  "freqai": {}}
    obj.sl_mult, obj.tp_mult = float(m.get("sl_mult", 1.5)), float(m.get("tp_mult", 3.0))
    obj.max_bars, obj.label_bars = int(m.get("max_bars", 24)), int(m.get("label_bars", 0))
    heads = obj._build_heads(df)
    lab = obj.set_freqai_targets(df.copy(), {})["&-outcome"].to_numpy(float)
    s, l, k = obj._ma_params()
    cd = cross_dir(df, s, l, k).to_numpy(float)
    a_ = ma_atr(df).to_numpy(float)
    nxt = np.r_[df["open"].to_numpy(float)[1:], np.nan]
    ev = pd.DataFrame({"date": df["date"], "cross": cd != 0.0, "sl": heads["sl"], "tp": heads["tp"], "to": heads["to"],
                       "R": lab, "pct": lab * obj.sl_mult * a_ / nxt * 100.0})
    d = ev[ev.cross].merge(pred[["date", col, "do_predict"]], on="date", how="inner")
    d = d[d.do_predict > 0.5].copy()
    d["year"] = d.date.dt.year
    H = obj._label_horizon()
    d = d[d.date < df["date"].iloc[-1] - pd.Timedelta(hours=2 * (H + 1))]   # хвост без будущего окна
    print(f"=== {a.identifier} {pair}: крестов с предсказанием {len(d)}, доля стопов {d.sl.mean():.2f}, "
          f"параметры метки H={H} sl={obj.sl_mult} tp={obj.tp_mult}")
    from scipy.stats import spearmanr
    rows = []
    for y, g in list(d.groupby("year")) + [("всего", d)]:
        sc, yy = g[col].to_numpy(float), g.sl.to_numpy(int)
        lo, hi = boot_ci(sc, yy) if len(g) > 30 else (np.nan, np.nan)
        rows.append({"год": y, "N": len(g), "стопов": int(yy.sum()), "AUC(sl)": round(auc(sc, yy), 3), "CI95": f"[{lo:.2f}; {hi:.2f}]",
                     "ρ(pred,R)": round(spearmanr(sc, g.R)[0], 3), "ρ(pred,%цены)": round(spearmanr(sc, g.pct)[0], 3)})
    print(pd.DataFrame(rows).to_string(index=False))
    d["q"] = pd.qcut(d[col].rank(method="first"), 5, labels=["Q1 низк", "Q2", "Q3", "Q4", "Q5 выс(вето)"])
    t = d.groupby("q", observed=True).agg(N=("sl", "size"), доля_стопов=("sl", "mean"), доля_тейков=("tp", "mean"),
                                          средний_R=("R", "mean"), средний_pct=("pct", "mean")).round(3)
    print("квинтили предсказания &-sl (Q5 = вето при q0.5 ≈ Q4+Q5):"); print(t.to_string())


if __name__ == "__main__":
    main()
