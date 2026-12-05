"""
Grid-Range, фабрика f1 (бриф §3 «Бенчмарк»): строки-эталоны по годам IS — купить и держать BTC / ETH и 200-SMA TSMOM (лонг при закрытии дня > SMA200,
иначе вне рынка; позиция с закрытия дня D со следующего дня) на нотионал 300 USDT на актив (стейк 100 × плечо 3), без издержек и фандинга.
Только годы окна (по умолчанию 2022–2025; 2026 не открывается). Для каждого: Σ USDT за год, доходность %, макс. просадка USDT внутри года (по дневному equity).

    bash runs/run_py.sh analytics/runs/grid_range/benchmark.py --out analytics/runs/grid_range/out/benchmark.md [--years 2022-2025]
"""
from __future__ import annotations

import argparse
import os

import pandas as pd

DATA = "/home/dev/trade/user-data-ai/data/binance/futures"
NOTIONAL = 300.0


def daily(pair: str) -> pd.Series:
    df = pd.read_feather(f"{DATA}/{pair}_USDT_USDT-2h-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df.set_index("date")["close"].resample("1D").last().dropna()


def year_rows(pnl: pd.Series, years: list) -> list:
    out = []
    for y in years:
        p = pnl[pnl.index.year == y]
        eq = p.cumsum()
        dd = float((eq.cummax().clip(lower=0) - eq).max()) if len(eq) else 0.0
        out.append((y, float(p.sum()), dd))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--years", default="2022-2025")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    y0, y1 = (int(x) for x in a.years.split("-"))
    years = list(range(y0, y1 + 1))
    lines = [f"# Бенчмарк-строки {y0}–{y1} (нотионал 300 USDT на актив, без издержек)", "",
             "| эталон | " + " | ".join(f"{y} Σ / DD" for y in years) + " | Σ за окно |", "|---|" + "---:|" * (len(years) + 1)]
    ts_sum = None
    for pair in ("BTC", "ETH"):
        d = daily(pair)
        ret = d.pct_change().fillna(0.0)
        bh = NOTIONAL * ret
        sma = d.rolling(200).mean()
        pos = (d > sma).astype(float).shift(1).fillna(0.0)
        ts = NOTIONAL * pos * ret
        ts_sum = ts if ts_sum is None else ts_sum.add(ts, fill_value=0.0)
        for name, s in ((f"купить и держать {pair}", bh), (f"200-SMA TSMOM {pair}", ts)):
            rows = year_rows(s, years)
            lines.append(f"| {name} | " + " | ".join(f"{v:+.0f} / {dd:.0f}" for _, v, dd in rows) + f" | {sum(v for _, v, _ in rows):+.0f} |")
    rows = year_rows(ts_sum / 2.0, years)
    lines.append("| 200-SMA TSMOM (BTC+ETH) ÷ 2 | " + " | ".join(f"{v:+.0f} / {dd:.0f}" for _, v, dd in rows) + f" | {sum(v for _, v, _ in rows):+.0f} |")
    text = "\n".join(lines)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
