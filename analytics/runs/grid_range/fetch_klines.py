"""
Grid-Range m5 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §13.4, блок B): свечи ETH/BTC публичным API Binance → feather формата freqtrade, проверка пропусков,
сверка спот ↔ перп; плюс ставки поддерживающей маржи пар из таблицы уровней freqtrade (модель ликвидации стенда).

    docker run ... python analytics/runs/grid_range/fetch_klines.py --out-dir <data_ethbtc>/binance/futures --mmr-out <out/m5/mmr.json>

Спот `api.binance.com/api/v3/klines` ETHBTC 1h / 2h с 2021-01-01 → `ETHBTCSPOT_USDT_USDT-{1h,2h}-futures.feather` (фандинг — нули);
перп `fapi.binance.com/fapi/v1/klines` ETHBTC 1h / 2h с 2023-04-01 → `ETHBTCPERP_USDT_USDT-…` + фандинг `fapi/v1/fundingRate` → `…-1h-funding_rate.feather`.
Имена — под загрузчик стенда (`<пара>_USDT_USDT-<ТФ>-futures.feather`); котировка — BTC (стейк 100 условных единиц).
"""
from __future__ import annotations

import argparse
import json
import os
import time
import urllib.request
from typing import List

import numpy as np
import pandas as pd

END = int(pd.Timestamp("2026-10-01", tz="UTC").value // 10 ** 6)


def get(url: str):
    for k in range(5):
        try:
            with urllib.request.urlopen(url, timeout=30) as r:
                return json.load(r)
        except Exception as e:  # noqa: BLE001 — повтор
            print(f"  повтор {k + 1}: {e}")
            time.sleep(2 + 3 * k)
    raise RuntimeError(url)


def klines(base: str, path: str, interval: str, start: str, limit: int) -> pd.DataFrame:
    t = int(pd.Timestamp(start, tz="UTC").value // 10 ** 6)
    rows: List = []
    while t < END:
        part = get(f"{base}{path}?symbol=ETHBTC&interval={interval}&startTime={t}&limit={limit}")
        if not part:
            break
        rows += part
        t = int(part[-1][0]) + 1
        time.sleep(0.2)
    df = pd.DataFrame([r[:6] for r in rows], columns=["date", "open", "high", "low", "close", "volume"])
    df["date"] = pd.to_datetime(df["date"].astype(np.int64), unit="ms", utc=True)
    for c in ("open", "high", "low", "close", "volume"):
        df[c] = df[c].astype(float)
    df = df[df["date"] < pd.Timestamp(END, unit="ms", tz="UTC")]
    return df.drop_duplicates("date").sort_values("date").reset_index(drop=True)


def gaps(df: pd.DataFrame, freq: str) -> str:
    full = pd.date_range(df["date"].iloc[0], df["date"].iloc[-1], freq=freq, tz="UTC")
    miss = len(full) - len(df)
    return f"{len(df)} свечей {df['date'].iloc[0]:%Y-%m-%d} → {df['date'].iloc[-1]:%Y-%m-%d}, пропусков {miss} ({100 * miss / len(full):.3f} %)"


def clean_perp(out_dir: str) -> None:
    """Сбой API Binance: у перпа ETHBTC отдельные свечи с ценой ETH/USDT (10.11.2023 08:00 и 15:00: ≈ 2100 вместо 0.057). Свечи перпа, у которых open / high / low / close
    отличается от закрытия спота того же времени больше чем на 50 %, удаляются (на сетке стенда — пропуск). Файлы перезаписываются, копия — *.raw.feather."""
    for tf in ("1h", "2h"):
        pp = os.path.join(out_dir, f"ETHBTCPERP_USDT_USDT-{tf}-futures.feather")
        sp = os.path.join(out_dir, f"ETHBTCSPOT_USDT_USDT-{tf}-futures.feather")
        p, s = pd.read_feather(pp), pd.read_feather(sp)
        raw = pp.replace(".feather", ".raw.feather")
        if not os.path.exists(raw):
            p.to_feather(raw)
        j = p.merge(s[["date", "close"]].rename(columns={"close": "cs"}), on="date", how="left")
        dev = (j[["open", "high", "low", "close"]].div(j["cs"], axis=0) - 1.0).abs().max(axis=1)
        bad = dev > 0.5
        print(f"перп {tf}: удалено свечей {int(bad.sum())}: {[str(t) for t in j.loc[bad, 'date']]}")
        p[~bad.values].reset_index(drop=True).to_feather(pp)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out-dir", required=True)
    ap.add_argument("--mmr-out", default="")
    ap.add_argument("--clean-only", action="store_true", help="только очистка перпа от сбойных свечей (файлы уже скачаны)")
    a = ap.parse_args()
    if a.clean_only:
        clean_perp(a.out_dir)
        print("CLEAN_OK")
        return
    os.makedirs(a.out_dir, exist_ok=True)
    # ставки поддерживающей маржи первого уровня (freqtrade берёт уровень по стейку 100–400 → первый)
    tiers = json.load(open("/freqtrade/freqtrade/exchange/binance_leverage_tiers.json"))
    mmr = {}
    for k, v in tiers.items():
        if k.endswith("/USDT:USDT") and v:
            t0 = min(v, key=lambda x: float(x.get("minNotional") or 0))
            mmr[k.split("/")[0]] = float(t0["maintenanceMarginRate"])
    os.makedirs(os.path.dirname(a.mmr_out), exist_ok=True)
    json.dump(mmr, open(a.mmr_out, "w"), indent=0)
    print(f"mmr: {len(mmr)} пар; BTC {mmr.get('BTC')}, ETH {mmr.get('ETH')}, ZEC {mmr.get('ZEC')}, DOT {mmr.get('DOT')}")
    out = {}
    for name, base, path, start, limit in (("SPOT", "https://api.binance.com", "/api/v3/klines", "2021-01-01", 1000),
                                           ("PERP", "https://fapi.binance.com", "/fapi/v1/klines", "2023-04-01", 1500)):
        for tf in ("1h", "2h"):
            df = klines(base, path, tf, start, limit)
            df.to_feather(os.path.join(a.out_dir, f"ETHBTC{name}_USDT_USDT-{tf}-futures.feather"))
            out[(name, tf)] = df
            print(f"ETHBTC {name} {tf}: {gaps(df, tf)}")
        if name == "SPOT":
            fr = pd.DataFrame({"date": out[(name, "1h")]["date"], "open": 0.0, "high": 0.0, "low": 0.0, "close": 0.0, "volume": 0.0})
        else:
            rows, t = [], int(pd.Timestamp(start, tz="UTC").value // 10 ** 6)
            while t < END:
                part = get(f"https://fapi.binance.com/fapi/v1/fundingRate?symbol=ETHBTC&startTime={t}&limit=1000")
                if not part:
                    break
                rows += part
                t = int(part[-1]["fundingTime"]) + 1
                time.sleep(0.2)
            fr = pd.DataFrame({"date": pd.to_datetime([int(r["fundingTime"]) // 3600000 * 3600000 for r in rows], unit="ms", utc=True),
                               "open": [float(r["fundingRate"]) for r in rows]})
            for c in ("high", "low", "close", "volume"):
                fr[c] = 0.0
            fr = fr.drop_duplicates("date").sort_values("date").reset_index(drop=True)
            print(f"фандинг перпа: {len(fr)} записей, среднее {fr['open'].mean():.6f}, |макс| {fr['open'].abs().max():.6f}, ненулевых {int((fr['open'] != 0).sum())}")
        fr.to_feather(os.path.join(a.out_dir, f"ETHBTC{name}_USDT_USDT-1h-funding_rate.feather"))
    # сверка спот ↔ перп по закрытиям 1h на общем окне
    s, p = out[("SPOT", "1h")].set_index("date")["close"], out[("PERP", "1h")].set_index("date")["close"]
    j = pd.concat([s, p], axis=1, keys=["s", "p"]).dropna()
    diff = 100 * (j["p"] / j["s"] - 1)
    rs, rp = np.log(j["s"]).diff().dropna(), np.log(j["p"]).diff().dropna()
    print(f"спот ↔ перп 1h: общих свечей {len(j)} ({j.index[0]:%Y-%m-%d} → {j.index[-1]:%Y-%m-%d}); базис медиана {diff.median():+.3f} %, |p95| {diff.abs().quantile(0.95):.3f} %; "
          f"корреляция часовых доходностей {rs.corr(rp):.4f}")
    print("FETCH_OK")


if __name__ == "__main__":
    main()
