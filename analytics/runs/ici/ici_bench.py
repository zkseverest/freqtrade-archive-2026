#!/usr/bin/env python3
"""
ICI — бенчмарк-строки итоговых таблиц (бриф §4): B&H BTC / ETH и 200-SMA TSMOM BTC / ETH по годам, номинал 300 USDT
(стейк 100 × плечо 3), комиссия 0.06 % на сторону. B&H — покупка по первому закрытию дня года, продажа по последнему.
TSMOM — по дневным закрытиям: позиция «лонг» на следующий день, если close > SMA200 (закрытые дни), иначе вне рынка;
PnL = номинал × доходность дня; комиссия на каждом входе / выходе.

    python3 analytics/runs/ici/ici_bench.py --data runs/grid_m7/data/binance/futures --out runs/ici/ft/bench.md
"""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import List

import numpy as np
import pandas as pd

NOTIONAL, FEE = 300.0, 0.0006
YEARS = [2022, 2023, 2024, 2025, 2026]


def daily_close(data: Path, pair: str) -> pd.Series:
    df = pd.read_feather(data / f"{pair}_USDT_USDT-2h-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df.set_index("date")["close"].resample("1D").last().dropna()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    md: List[str] = ["# ICI — бенчмарк-строки (номинал 300 USDT, комиссия 0.06 % / сторона; 2026 — по 2026-09-29)\n",
                     "| бенчмарк | " + " | ".join(str(y) for y in YEARS) + " | Σ IS 2022–2025 | USDT / год IS |",
                     "|---|" + "---|" * (len(YEARS) + 2)]
    for pair in ("BTC", "ETH"):
        c = daily_close(Path(a.data), pair)
        cells, s_is = [], 0.0
        for y in YEARS:
            cy = c[c.index.year == y]
            v = NOTIONAL * (cy.iloc[-1] / cy.iloc[0] - 1) - 2 * FEE * NOTIONAL
            cells.append(f"{v:+.0f}")
            s_is += v if y < 2026 else 0.0
        md.append(f"| B&H {pair} | " + " | ".join(cells) + f" | {s_is:+.0f} | {s_is / 4:+.0f} |")
        sma = c.rolling(200, min_periods=200).mean()
        pos = (c > sma).astype(float).shift(1).fillna(0.0)          # сигнал закрытого дня → позиция следующего дня
        ret = c.pct_change().fillna(0.0)
        pnl = NOTIONAL * pos * ret - FEE * NOTIONAL * pos.diff().abs().fillna(0.0)
        cells, s_is = [], 0.0
        for y in YEARS:
            v = float(pnl[pnl.index.year == y].sum())
            cells.append(f"{v:+.0f}")
            s_is += v if y < 2026 else 0.0
        md.append(f"| 200-SMA TSMOM {pair} (лонг / вне рынка) | " + " | ".join(cells) + f" | {s_is:+.0f} | {s_is / 4:+.0f} |")
    txt = "\n".join(md)
    Path(a.out).write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
