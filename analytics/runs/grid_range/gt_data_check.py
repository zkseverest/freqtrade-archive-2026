"""
Grid TF (фабрика Grid_TF_Compare, t·0): проверка данных 10 пар на ВПС2 — первая / последняя свеча, число баров, пропуски на регулярной
сетке по ТФ (1h / 2h / 4h) и фандинг; выравнивание 4h-баров (часы начала), баров в сутки.
    python analytics/runs/grid_range/gt_data_check.py [--pairs BTC ETH ...] [--data-dir ...]
"""
from __future__ import annotations

import argparse
from typing import List

import pandas as pd

PAIRS = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()   # состав v1.1 (решение пользователя 15.10 ≈ 15:30 UTC)
DATA_DIR = "/home/dev/trade/user-data-ai/data/binance/futures"


def check(pair: str, data_dir: str) -> List[str]:
    """Строки отчёта по паре: ТФ, первая / последняя дата, N, доля пропусков 2022–2025, часы начала баров, баров в сутки."""
    rows: List[str] = []
    for tf in ("1h", "2h", "4h"):
        path = f"{data_dir}/{pair}_USDT_USDT-{tf}-futures.feather"
        try:
            df = pd.read_feather(path)
        except FileNotFoundError:
            rows.append(f"| {pair} | {tf} | нет файла | | | | | |")
            continue
        d = pd.to_datetime(df["date"], utc=True).sort_values().drop_duplicates()
        grid = pd.date_range(d.iloc[0], d.iloc[-1], freq=tf, tz="UTC")
        win = grid[(grid.year >= 2022) & (grid.year <= 2025)]
        miss = 1.0 - len(win.intersection(pd.DatetimeIndex(d))) / max(len(win), 1)
        hours = sorted(set(d.dt.hour.unique().tolist()))
        per_day = d[(d.dt.year == 2024)].dt.date.value_counts().median()
        rows.append(f"| {pair} | {tf} | {d.iloc[0]:%Y-%m-%d %H:%M} | {d.iloc[-1]:%Y-%m-%d %H:%M} | {len(d)} | {miss:.4%} | "
                    f"{','.join(str(h) for h in hours)} | {per_day:.0f} |")
    fpath = f"{data_dir}/{pair}_USDT_USDT-1h-funding_rate.feather"
    try:
        f = pd.read_feather(fpath)
        fd = pd.to_datetime(f["date"], utc=True)
        rows.append(f"| {pair} | funding | {fd.min():%Y-%m-%d %H:%M} | {fd.max():%Y-%m-%d %H:%M} | {len(f)} | | | |")
    except FileNotFoundError:
        rows.append(f"| {pair} | funding | нет файла | | | | | |")
    return rows


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", nargs="*", default=PAIRS)
    ap.add_argument("--data-dir", default=DATA_DIR)
    a = ap.parse_args()
    print("| пара | ТФ | первая | последняя | N | пропуски 2022–25 | часы начала | баров/сутки 2024 |")
    print("|---|---|---|---|---:|---:|---|---:|")
    for p in a.pairs:
        for r in check(p, a.data_dir):
            print(r)


if __name__ == "__main__":
    main()
