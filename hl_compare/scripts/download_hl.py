"""Загрузка свечей и фандинга Hyperliquid для сравнения Binance ↔ Hyperliquid.

Ограничение API Hyperliquid: `candleSnapshot` отдаёт только последние 5000 свечей
(1h ≈ 208 дней, 2h ≈ 416 дней, 4h ≈ 833 дня). История фандинга (`fundingHistory`)
доступна полностью, постранично по 500 записей; ставка почасовая.

Результат (формат freqtrade, feather):
  <out>/futures/<COIN>_USDC_USDC-<tf>-futures.feather       — date, open, high, low, close, volume
  <out>/futures/<COIN>_USDC_USDC-1h-funding_rate.feather     — date, funding_rate, premium

Запуск (VPS-2, внутри контейнера freqtrade):
  python download_hl.py --out /w/data/hyperliquid --coins ETH BTC ... --tfs 1h 2h 4h
"""
from __future__ import annotations

import argparse
import json
import time
import urllib.request
from pathlib import Path

import pandas as pd

API = "https://api.hyperliquid.xyz/info"
TF_MS = {"1h": 3_600_000, "2h": 7_200_000, "4h": 14_400_000, "1d": 86_400_000}


def post(body: dict, retries: int = 5) -> list | dict:
    """POST к info-API Hyperliquid с повторами при 429/сетевых сбоях."""
    for i in range(retries):
        try:
            req = urllib.request.Request(API, data=json.dumps(body).encode(),
                                         headers={"Content-Type": "application/json"})
            return json.load(urllib.request.urlopen(req, timeout=60))
        except Exception as e:  # noqa: BLE001 — сеть/лимиты, повторяем
            wait = 2 ** i
            print(f"  повтор {i + 1}/{retries} через {wait}с: {e}")
            time.sleep(wait)
    raise RuntimeError(f"HL API не ответил: {body}")


def ft_name(coin: str) -> str:
    """Имя файла в стиле freqtrade: ETH → ETH_USDC_USDC."""
    return f"{coin}_USDC_USDC"


def fetch_candles(coin: str, tf: str) -> pd.DataFrame:
    """Все доступные свечи (последние 5000); незакрытая текущая свеча отбрасывается."""
    now = int(time.time() * 1000)
    raw = post({"type": "candleSnapshot",
                "req": {"coin": coin, "interval": tf, "startTime": 0, "endTime": now}})
    if not raw:
        return pd.DataFrame(columns=["date", "open", "high", "low", "close", "volume"])
    df = pd.DataFrame(raw)
    df = df[df["T"] < now]  # только закрытые свечи
    out = pd.DataFrame({
        "date": pd.to_datetime(df["t"], unit="ms", utc=True),
        "open": df["o"].astype(float), "high": df["h"].astype(float),
        "low": df["l"].astype(float), "close": df["c"].astype(float),
        "volume": df["v"].astype(float),
    })
    return out.drop_duplicates("date").sort_values("date").reset_index(drop=True)


def fetch_funding(coin: str) -> pd.DataFrame:
    """Полная история почасового фандинга (постранично по 500)."""
    rows: list[dict] = []
    start = 0
    now = int(time.time() * 1000)
    while start < now:
        part = post({"type": "fundingHistory", "coin": coin, "startTime": start})
        if not part:
            break
        rows.extend(part)
        last = max(int(r["time"]) for r in part)
        if len(part) < 500 or last <= start:
            break
        start = last + 1
        time.sleep(0.15)
    if not rows:
        return pd.DataFrame(columns=["date", "funding_rate", "premium"])
    df = pd.DataFrame(rows)
    # время выплаты = начало часа (в ответе миллисекунды «хвостом», напр. ...600048)
    date = pd.to_datetime(df["time"].astype("int64"), unit="ms", utc=True).dt.floor("h")
    out = pd.DataFrame({"date": date, "funding_rate": df["fundingRate"].astype(float),
                        "premium": df["premium"].astype(float)})
    return out.drop_duplicates("date", keep="last").sort_values("date").reset_index(drop=True)


def main() -> None:
    """Точка входа: свечи по всем ТФ + фандинг для списка монет."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--coins", nargs="+", required=True)
    ap.add_argument("--tfs", nargs="+", default=["1h", "2h", "4h"])
    a = ap.parse_args()
    fdir = Path(a.out) / "futures"
    fdir.mkdir(parents=True, exist_ok=True)
    for coin in a.coins:
        for tf in a.tfs:
            df = fetch_candles(coin, tf)
            df.to_feather(fdir / f"{ft_name(coin)}-{tf}-futures.feather")
            span = f"{df.date.min():%Y-%m-%d %H:%M} … {df.date.max():%Y-%m-%d %H:%M}" if len(df) else "—"
            print(f"{coin:6s} {tf:3s} {len(df):5d} свечей  {span}")
            time.sleep(0.2)
        fr = fetch_funding(coin)
        fr.to_feather(fdir / f"{ft_name(coin)}-1h-funding_rate.feather")
        span = f"{fr.date.min():%Y-%m-%d} … {fr.date.max():%Y-%m-%d %H:%M}" if len(fr) else "—"
        print(f"{coin:6s} funding {len(fr):6d} записей  {span}")


if __name__ == "__main__":
    main()
