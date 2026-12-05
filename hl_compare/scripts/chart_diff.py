"""Статистика расхождений графиков Binance ↔ Hyperliquid на общем периоде.

По каждой паре и ТФ (только период, где есть свечи HL):
  * basis — медиана (close_HL / close_BN − 1) в б.п. (знак: HL дороже > 0), |Δclose| p50/p95;
  * corr — корреляция лог-доходностей бар-к-бару;
  * range — медиана отношения (high−low) HL/BN, ATR14 HL/BN;
  * wick — p95 |Δhigh|, |Δlow| в б.п.;
  * vol — медиана отношения объёма HL/BN (в монетах);
  * кресты EMA 5/20 и 10/50 — доля крестов BN, у которых на HL тот же крест на том же баре
    (±0) и в пределах ±1 бара; число крестов на обеих биржах;
  * фандинг — годовая ставка BN и HL (среднее × периодов в году), корреляция 8-часовых сумм.

Запуск: python chart_diff.py --bin <dir> --hl <dir> --out <csv>
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

COIN_MAP: dict[str, str] = {"kSHIB": "1000SHIB"}


def rd(path: Path) -> pd.DataFrame | None:
    """Чтение feather с датой UTC."""
    if not path.exists():
        return None
    df = pd.read_feather(path)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df


def atr(df: pd.DataFrame, n: int = 14) -> pd.Series:
    """ATR (простое скользящее среднее истинного диапазона)."""
    pc = df["close"].shift(1)
    tr = pd.concat([df["high"] - df["low"], (df["high"] - pc).abs(), (df["low"] - pc).abs()], axis=1).max(axis=1)
    return tr.rolling(n).mean()


def crosses(close: pd.Series, s: int, l: int) -> pd.Series:
    """+1 — крест вверх, −1 — вниз, 0 — нет (EMA s/l по close)."""
    d = np.sign(close.ewm(span=s, adjust=False).mean() - close.ewm(span=l, adjust=False).mean())
    return (d - d.shift(1)).fillna(0).clip(-1, 1).astype(int)


def cross_match(cb: pd.Series, ch: pd.Series, tol: int) -> float:
    """Доля крестов BN, у которых на HL есть крест того же знака в пределах ±tol баров."""
    ib = np.flatnonzero(cb.values)
    if len(ib) == 0:
        return float("nan")
    hv = ch.values
    ok = 0
    for i in ib:
        lo, hi = max(0, i - tol), min(len(hv), i + tol + 1)
        ok += int((hv[lo:hi] == cb.values[i]).any())
    return ok / len(ib)


def pair_stats(bn: pd.DataFrame, hl: pd.DataFrame) -> dict[str, float]:
    """Метрики расхождения на общем периоде двух рядов одного ТФ."""
    # индикаторы считаем на каждом ряду целиком (прогрев), сравниваем на пересечении
    for df in (bn, hl):
        df["atr"] = atr(df)
        df["x520"] = crosses(df["close"], 5, 20)
        df["x1050"] = crosses(df["close"], 10, 50)
        df["lr"] = np.log(df["close"]).diff()
    m = bn.merge(hl, on="date", suffixes=("_b", "_h"))
    m = m.iloc[60:]  # отбрасываем прогрев EMA на стыке
    bp = lambda x: 1e4 * x  # noqa: E731
    dc = m["close_h"] / m["close_b"] - 1
    r: dict[str, float] = {
        "bars": len(m),
        "start": str(m["date"].min())[:10],
        "basis_bp_med": bp(dc.median()),
        "dclose_bp_p50": bp(dc.abs().median()),
        "dclose_bp_p95": bp(dc.abs().quantile(0.95)),
        "ret_corr": m["lr_b"].corr(m["lr_h"]),
        "range_ratio_med": ((m["high_h"] - m["low_h"]) / (m["high_b"] - m["low_b"])).replace(np.inf, np.nan).median(),
        "atr_ratio_med": (m["atr_h"] / m["atr_b"]).median(),
        "dhigh_bp_p95": bp((m["high_h"] / m["high_b"] - 1).abs().quantile(0.95)),
        "dlow_bp_p95": bp((m["low_h"] / m["low_b"] - 1).abs().quantile(0.95)),
        "vol_ratio_med": (m["volume_h"] / m["volume_b"]).replace(np.inf, np.nan).median(),
    }
    for k in ("x520", "x1050"):
        cb, ch = m[f"{k}_b"].reset_index(drop=True), m[f"{k}_h"].reset_index(drop=True)
        r[f"{k}_n_bn"] = int((cb != 0).sum())
        r[f"{k}_n_hl"] = int((ch != 0).sum())
        r[f"{k}_same_bar"] = cross_match(cb, ch, 0)
        r[f"{k}_pm1"] = cross_match(cb, ch, 1)
    return r


def funding_stats(bf: pd.DataFrame | None, hf: pd.DataFrame | None, start: pd.Timestamp) -> dict[str, float]:
    """Годовая ставка фандинга BN/HL и корреляция 8-часовых сумм на общем периоде."""
    if bf is None or hf is None:
        return {}
    col = "funding_rate" if "funding_rate" in bf.columns else "open"
    b = bf.set_index("date")[col]
    h = hf.set_index("date")["funding_rate"]
    b, h = b[b.index >= start], h[h.index >= start]
    days = max((min(b.index.max(), h.index.max()) - start).days, 1)
    b8 = b.resample("8h").sum()
    h8 = h.resample("8h").sum()
    j = pd.concat([b8, h8], axis=1, keys=["b", "h"]).dropna()
    return {
        "fund_bn_apr_pct": 100 * b.sum() * 365 / days,
        "fund_hl_apr_pct": 100 * h.sum() * 365 / days,
        "fund_8h_corr": j["b"].corr(j["h"]),
        "fund_bn_int_h": float(b.index.to_series().diff().dt.total_seconds().median() / 3600),
    }


def main() -> None:
    """Точка входа: таблица «пара × ТФ» в CSV."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", required=True)
    ap.add_argument("--hl", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--end", default="2026-09-23")
    a = ap.parse_args()
    bdir, hdir = Path(a.bin), Path(a.hl)
    end = pd.Timestamp(a.end, tz="UTC")
    rows = []
    coins = sorted({p.name.split("_USDC_USDC")[0] for p in hdir.glob("*_USDC_USDC-*-futures.feather")})
    for coin in coins:
        pair = COIN_MAP.get(coin, coin)
        for tf in ("1h", "2h", "4h"):
            hl = rd(hdir / f"{coin}_USDC_USDC-{tf}-futures.feather")
            bn = rd(bdir / f"{pair}_USDT_USDT-{tf}-futures.feather")
            if hl is None or bn is None or hl.empty:
                continue
            hl, bn = hl[hl.date < end].reset_index(drop=True), bn[bn.date < end].reset_index(drop=True)
            r = {"pair": pair, "tf": tf, **pair_stats(bn.copy(), hl.copy())}
            if tf == "4h":  # фандинг — один раз на пару, на периоде 4h
                r.update(funding_stats(rd(bdir / f"{pair}_USDT_USDT-1h-funding_rate.feather"),
                                       rd(hdir / f"{coin}_USDC_USDC-1h-funding_rate.feather"),
                                       hl["date"].min()))
            rows.append(r)
            print(pair, tf, {k: (round(v, 3) if isinstance(v, float) else v) for k, v in r.items() if k not in ("pair", "tf")})
    pd.DataFrame(rows).to_csv(a.out, index=False)


if __name__ == "__main__":
    main()
