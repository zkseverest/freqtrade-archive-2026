#!/usr/bin/env python3
"""MACross-2H: диагностика одной пары по годам — сделки конфига (стенд) и путь цены (свечи 2h).

По каждому году: сделки (N, long/short Σ, WR, PF, причины выхода, средняя длительность, Σ по месяцам)
и рынок (доходность закрытия, просадка цены, ATR14 % к цене, число крестов заданной пары скользящих,
медиана свечей между крестами). Нужен, чтобы отделить «стратегия не ловит тренд» от «год без тренда».

Запуск на VPS-2 (docker, analytics/backtest_results/data примонтированы):
  python3 analytics/runs/_m2h_pair_diag.py --pair ZEC --cfg v2b_zec_r1 [--years 2021..2026]
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

YEARS = [2021, 2022, 2023, 2024, 2025, 2026]


def trades(z: Path) -> pd.DataFrame:
    """Сделки из zip-результата freqtrade."""
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    t = pd.DataFrame(list(d["strategy"].values())[0]["trades"])
    if t.empty:
        return t
    t["open"] = pd.to_datetime(t["open_date"])
    t["close"] = pd.to_datetime(t["close_date"])
    t["hours"] = (t["close"] - t["open"]).dt.total_seconds() / 3600
    t["side"] = np.where(t.get("is_short", False), "short", "long")
    return t


def pf(x: pd.Series) -> float:
    """Profit factor."""
    pos, neg = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return pos / neg if neg > 0 else float("inf")


def ma(s: pd.Series, kind: str, n: int) -> pd.Series:
    """Скользящая ema/sma/wma по закрытиям."""
    if kind == "ema":
        return s.ewm(span=n, adjust=False).mean()
    if kind == "sma":
        return s.rolling(n).mean()
    w = np.arange(1, n + 1, dtype=float)
    return s.rolling(n).apply(lambda a: float(np.dot(a, w) / w.sum()), raw=True)


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: диагностика пары по годам")
    ap.add_argument("--pair", required=True)
    ap.add_argument("--cfg", required=True, help="имя конфига (zip <cfg>_<год>.zip)")
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    ap.add_argument("--configs", default="/freqtrade/configs/pairs/m2h")
    ap.add_argument("--data", default="/freqtrade/data/binance/futures")
    args = ap.parse_args()

    cfg = json.loads((Path(args.configs) / f"{args.cfg}.json").read_text())["macross"]
    kind, sp, lp = cfg.get("kind", "ema"), int(cfg["short"]), int(cfg["long"])
    print(f"=== {args.pair}: {args.cfg} · {kind}{sp}/{lp} SL {cfg['sl_mult']} TP {cfg['tp_mult']} ATR · hb {cfg['max_bars']} ===")

    # --- сделки по годам
    rows = []
    monthly = {}
    for y in YEARS:
        z = Path(args.zips) / f"{args.cfg}_{y}.zip"
        if not z.exists():
            continue
        t = trades(z)
        if t.empty:
            rows.append({"год": y, "N": 0})
            continue
        r = {"год": y, "N": len(t), "Σ": round(t.profit_abs.sum()), "PF": round(pf(t.profit_abs), 2),
             "WR": round((t.profit_abs > 0).mean(), 2),
             "ср.выигр": round(t.profit_abs[t.profit_abs > 0].mean(), 1),
             "ср.проигр": round(t.profit_abs[t.profit_abs < 0].mean(), 1),
             "ч/сделку": round(t.hours.mean()),
             "long N/Σ": f"{(t.side == 'long').sum()}/{t.profit_abs[t.side == 'long'].sum():+.0f}",
             "short N/Σ": f"{(t.side == 'short').sum()}/{t.profit_abs[t.side == 'short'].sum():+.0f}"}
        for reason, g in t.groupby("exit_reason"):
            r[f"{reason}"] = f"{len(g)}/{g.profit_abs.sum():+.0f}"
        rows.append(r)
        monthly[y] = t.groupby(t.close.dt.month).profit_abs.sum().round().astype(int).to_dict()
    pd.set_option("display.width", 320)
    print("\n--- сделки по годам (причина выхода: N/Σ) ---")
    print(pd.DataFrame(rows).fillna("").to_string(index=False))
    print("\n--- Σ по месяцам (закрытие сделки) ---")
    print(pd.DataFrame(monthly).fillna(0).astype(int).T.to_string())

    # --- путь цены
    files = list(Path(args.data).glob(f"{args.pair}_USDT_USDT-2h-futures.feather"))
    if not files:
        print(f"\nнет свечей 2h для {args.pair} в {args.data}")
        return
    df = pd.read_feather(files[0])
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.sort_values("date").reset_index(drop=True)
    tr = np.maximum(df.high - df.low, np.maximum((df.high - df.close.shift()).abs(), (df.low - df.close.shift()).abs()))
    df["atr_pct"] = tr.rolling(14).mean() / df.close * 100
    diff = ma(df.close, kind, sp) - ma(df.close, kind, lp)
    df["cross"] = (np.sign(diff) != np.sign(diff.shift())) & diff.notna() & diff.shift().notna()
    prow = []
    for y in YEARS:
        g = df[df.date.dt.year == y]
        if g.empty:
            continue
        c0, c1 = float(g.close.iloc[0]), float(g.close.iloc[-1])
        runmax = g.close.cummax()
        dd = float(((g.close - runmax) / runmax).min() * 100)
        runmin = g.close.cummin()
        up = float(((g.close - runmin) / runmin).max() * 100)
        idx = np.flatnonzero(g.cross.to_numpy())
        gaps = np.diff(idx) if len(idx) > 1 else np.array([])
        # доля времени, когда |diff| > 1 ATR (расстояние между скользящими) — грубая мера «трендовости»
        atr_abs = tr.rolling(14).mean().loc[g.index]
        sep = float(((diff.loc[g.index].abs() / atr_abs) > 1.0).mean())
        prow.append({"год": y, "свечей": len(g), "цена нач→кон": f"{c0:.1f}→{c1:.1f}", "доходн %": round((c1 / c0 - 1) * 100),
                     "макс DD цены %": round(dd), "макс рост от мин %": round(up),
                     "ATR14 % медиана": round(float(g.atr_pct.median()), 2),
                     f"крестов {kind}{sp}/{lp}": len(idx), "медиана свечей между": int(np.median(gaps)) if len(gaps) else None,
                     "доля крестов < 12 свечей": round(float((gaps < 12).mean()), 2) if len(gaps) else None,
                     "доля времени |MA-MA| > 1 ATR": round(sep, 2)})
    print("\n--- путь цены и кресты по годам ---")
    print(pd.DataFrame(prow).to_string(index=False))


if __name__ == "__main__":
    main()
