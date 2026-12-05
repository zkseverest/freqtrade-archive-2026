"""Сборка «склеенного» каталога данных: Binance до начала истории HL, Hyperliquid после.

Зачем: у HL доступны только последние 5000 свечей, а стратегиям нужен прогрев
(startup до 2400 свечей) и окно обучения FreqAI (120–365 дней). Склейка даёт тот же
объём истории, что и у Binance, но начиная с T0 (первая свеча HL на данном ТФ) все
свечи — с Hyperliquid. Имена файлов — как у Binance (`ETH_USDT_USDT-4h-futures.feather`),
чтобы конфиги и стратегии ботов работали без правок.

Правила:
  * OHLCV 1h/2h/4h: Binance date < T0_tf  +  HL date ≥ T0_tf;
  * funding_rate: HL (почасовая ставка, полная история) с первой записи HL, до неё — Binance;
  * mark 1h: у HL нет истории mark-цены → прокси = HL 1h свечи с T0_1h, до неё — Binance mark.

Запуск: python build_splice.py --bin /w/data/bin/binance/futures --hl /w/data/hyperliquid/futures
                               --out /w/data/hls/binance/futures
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import pandas as pd

# монета HL → пара Binance (имя файла)
COIN_MAP: dict[str, str] = {"kSHIB": "1000SHIB"}


def rd(path: Path) -> pd.DataFrame | None:
    """Чтение feather с приведением даты к UTC; None, если файла нет."""
    if not path.exists():
        return None
    df = pd.read_feather(path)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df.sort_values("date").reset_index(drop=True)


def splice(bn: pd.DataFrame | None, hl: pd.DataFrame, cols: list[str]) -> tuple[pd.DataFrame, pd.Timestamp]:
    """Binance до первой даты HL + HL начиная с неё."""
    t0 = hl["date"].min()
    parts = []
    if bn is not None:
        parts.append(bn.loc[bn["date"] < t0, cols])
    parts.append(hl[cols])
    out = pd.concat(parts, ignore_index=True).drop_duplicates("date", keep="last")
    return out.sort_values("date").reset_index(drop=True), t0


def main() -> None:
    """Точка входа: склейка всех монет, найденных в каталоге HL."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--bin", required=True)
    ap.add_argument("--hl", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--tfs", nargs="+", default=["1h", "2h", "4h"])
    a = ap.parse_args()
    bdir, hdir, odir = Path(a.bin), Path(a.hl), Path(a.out)
    odir.mkdir(parents=True, exist_ok=True)
    ocols = ["date", "open", "high", "low", "close", "volume"]
    t0s: dict[str, dict[str, str]] = {}

    coins = sorted({p.name.split("_USDC_USDC")[0] for p in hdir.glob("*_USDC_USDC-*-futures.feather")})
    for coin in coins:
        pair = COIN_MAP.get(coin, coin)
        t0s[pair] = {}
        for tf in a.tfs:
            hl = rd(hdir / f"{coin}_USDC_USDC-{tf}-futures.feather")
            if hl is None or hl.empty:
                continue
            bn = rd(bdir / f"{pair}_USDT_USDT-{tf}-futures.feather")
            out, t0 = splice(bn, hl, ocols)
            out.to_feather(odir / f"{pair}_USDT_USDT-{tf}-futures.feather")
            t0s[pair][tf] = str(t0)
        # фандинг: HL целиком (почасовой), до его начала — Binance (8-часовой)
        hf = rd(hdir / f"{coin}_USDC_USDC-1h-funding_rate.feather")
        bf = rd(bdir / f"{pair}_USDT_USDT-1h-funding_rate.feather")
        if hf is not None and not hf.empty:
            if bf is not None and "open" in bf.columns and "funding_rate" not in bf.columns:
                bf = bf.rename(columns={"open": "funding_rate"})
            fr, t0f = splice(bf, hf, ["date", "funding_rate"])
            fr.to_feather(odir / f"{pair}_USDT_USDT-1h-funding_rate.feather")
            t0s[pair]["funding"] = str(t0f)
        # mark-прокси: HL 1h последняя цена с T0_1h, до неё — Binance mark
        h1 = rd(hdir / f"{coin}_USDC_USDC-1h-futures.feather")
        bm = rd(bdir / f"{pair}_USDT_USDT-1h-mark.feather")
        if h1 is not None and not h1.empty:
            mk, _ = splice(bm, h1, ocols)
            mk.to_feather(odir / f"{pair}_USDT_USDT-1h-mark.feather")
        print(pair, t0s[pair])
    (odir.parent.parent / "splice_t0.json").write_text(json.dumps(t0s, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
