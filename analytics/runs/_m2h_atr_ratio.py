"""
Ветка MACross-2H — перевод размеров барьеров между ТФ: отношение ATR14 на 4h к ATR14 на 2h
(в тех же единицах цены) по парам, медиана и квартили за 2022–2025. Нужен для сверки версий
4h и 2h (вопрос пользователя 07.09.2026: «размеры тейк/стоп такие же?» — они в ATR своего ТФ,
поэтому «3 ATR» на 4h и на 2h — разные расстояния в цене).

ЗАПУСК (VPS-2, docker; data примонтирован в /data)
  python3 analytics/runs/_m2h_atr_ratio.py --pairs XLM,DASH,AVAX
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd


def atr14(df: pd.DataFrame) -> pd.Series:
    """ATR14 по Уайлдеру (как `ma_atr` в движке: EWM alpha=1/14 от true range)."""
    prev = df["close"].shift(1)
    tr = pd.concat([df["high"] - df["low"], (df["high"] - prev).abs(), (df["low"] - prev).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / 14, adjust=False).mean()


def load(data_dir: Path, pair: str, tf: str) -> pd.DataFrame:
    """Feather пары; индекс date."""
    df = pd.read_feather(data_dir / f"{pair}_USDT_USDT-{tf}-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.set_index("date").sort_index()
    return df[~df.index.duplicated(keep="first")]


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: отношение ATR14 4h / 2h")
    ap.add_argument("--data-dir", dest="data_dir", default="/data/binance/futures")
    ap.add_argument("--pairs", default="XLM,DASH,AVAX")
    args = ap.parse_args()
    d = Path(args.data_dir)
    rows = []
    for pair in [p.strip().upper() for p in args.pairs.split(",")]:
        a4 = atr14(load(d, pair, "4h"))
        a2 = atr14(load(d, pair, "2h"))
        j = pd.concat([a4.rename("a4"), a2.rename("a2")], axis=1).dropna()
        j = j[(j.index >= "2022-01-01") & (j.index < "2026-01-01")]
        r = (j.a4 / j.a2)
        cl = load(d, pair, "2h")["close"].reindex(j.index)
        rows.append({"pair": pair, "n_bars": len(j),
                     "ratio_p25": round(float(r.quantile(0.25)), 3), "ratio_med": round(float(r.median()), 3),
                     "ratio_p75": round(float(r.quantile(0.75)), 3),
                     "atr2h_pct_med": round(float((j.a2 / cl).median() * 100), 3),
                     "atr4h_pct_med": round(float((j.a4 / cl).median() * 100), 3)})
    r = pd.DataFrame(rows)
    print("=== ATR14(4h) / ATR14(2h) на общих барах 2022–2025; ATR в % цены ===")
    print(r.to_string(index=False))
    print("справочно: √2 =", round(float(np.sqrt(2)), 3))


if __name__ == "__main__":
    main()
