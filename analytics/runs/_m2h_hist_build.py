#!/usr/bin/env python3
"""
История предсказаний для старта dry-ботов 36–40 из walk-forward бэктеста (24.09.2026; порядок — отчёт агента 07 §7.2).

Для каждого бота: сетка 2h от 2025-06-01 до последнего бара данных; до первого окна предсказаний — нули с do_predict 0
(как у FreqAI при простое — история должна покрывать датафрейм бота с первой строки, иначе `set_initial_return_values`
сместит её позиционно); далее — предсказания `models/hist_botNN/backtesting_predictions/*.feather` (все головы,
`_mean/_std`, do_predict 1); `high/low/close_price` из свечей. Порядок колонок — как в historic_predictions.pkl живого
ML-бота: головы в порядке dk.label_list, do_predict, high_price, low_price, close_price, date_pred.
Результат: models/hist_botNN/hist_rebuilt.feather. ЗАПУСК (VPS-2, docker): python _m2h_hist_build.py
"""
from __future__ import annotations

import glob
from pathlib import Path

import numpy as np
import pandas as pd

M = Path("/freqtrade/models")
DATA = Path("/freqtrade/data/binance/futures/ZEC_USDT_USDT-2h-futures.feather")
START = pd.Timestamp("2025-06-01", tz="UTC")

candles = pd.read_feather(DATA)
candles["date"] = pd.to_datetime(candles["date"], utc=True)
candles = candles[["date", "high", "low", "close"]].rename(columns={"high": "high_price", "low": "low_price", "close": "close_price"})
for n in (36, 37, 38, 39, 40):
    fs = sorted(glob.glob(str(M / f"hist_bot{n}/backtesting_predictions/*.feather")))
    pred = pd.concat([pd.read_feather(f) for f in fs]).drop_duplicates("date").sort_values("date")
    pred["date"] = pd.to_datetime(pred["date"], utc=True)
    labels = [c for c in pred.columns if c not in ("date", "do_predict")]
    end = max(pred["date"].max(), candles["date"].max())
    grid = pd.DataFrame({"date": pd.date_range(START, end, freq="2h")})
    df = grid.merge(pred, on="date", how="left").merge(candles, on="date", how="left")
    df["do_predict"] = df["do_predict"].fillna(0.0)
    for c in labels:
        df[c] = df[c].fillna(0.0)
    for c in ("high_price", "low_price", "close_price"):
        df[c] = df[c].ffill().bfill()
    df = df.rename(columns={"date": "date_pred"})
    df = df[labels + ["do_predict", "high_price", "low_price", "close_price", "date_pred"]]
    for c in df.columns:
        if c != "date_pred":
            df[c] = df[c].astype("float64")
    df["date_pred"] = df["date_pred"].astype("datetime64[ms, UTC]")
    assert df["date_pred"].is_monotonic_increasing and not df["date_pred"].duplicated().any()
    out = M / f"hist_bot{n}/hist_rebuilt.feather"
    df.reset_index(drop=True).to_feather(out)
    print(f"bot{n}: {len(df)} строк, do_predict=1: {int((df.do_predict == 1).sum())}, "
          f"{df.date_pred.iloc[0]:%Y-%m-%d} → {df.date_pred.iloc[-1]:%Y-%m-%d %H:%M}, колонки {list(df.columns)}")
