#!/usr/bin/env python3
"""Трек ZEC — профиль года (вопрос пользователя 14.09.2026: «низкая волатильность? боковик? в чём причина 2023?»).

По свечам ZEC 2h, по годам 2022–2026:
  • цена: старт → финиш, изменение %, диапазон (max/min − 1);
  • волатильность: медиана ATR14/close (%), реализованная годовая вола 2h-лог-доходностей;
  • трендовость: медиана efficiency ratio на 20 дневных барах, медиана дневного ADX14, доля дней ADX > 25;
  • кресты e5/20: число, медианный интервал между крестами (бары), доля «пилы» (интервал ≤ 12 баров = сутки);
  • исходы ВСЕХ крестов при барьере 36 свечей (tp / sl / таймаут, средний итог таймаута в ATR) и отдельно
    крестов, которые ДОСТАЛИСЬ СЛОТУ (сделки базы z8_z1 по open_date) — эффект слота;
  • исходы крестов «после пилы» (интервал от предыдущего креста ≤ 12 баров) против «изолированных».
Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_year_profile.py
"""
from __future__ import annotations

import json
import sys
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
import pandas_ta as ta

sys.path.insert(0, "/home/dev/trade")
from analytics.signals._ma_cross_core import atr as ma_atr, cross_dir  # noqa: E402

FEATHER = "/home/dev/trade/user-data-ai/data/binance/futures/ZEC_USDT_USDT-2h-futures.feather"
ZIPS = Path("/freqtrade/backtest_results/m2h/m2h")
YEARS = (2022, 2023, 2024, 2025, 2026)
H, SL, TP = 36, 3.0, 6.0


def trade_opens(cfg: str, year: int) -> set:
    z = ZIPS / f"{cfg}_{year}.zip"
    if not z.exists():
        return set()
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        t = list(json.load(zf.open(name))["strategy"].values())[0]["trades"]
    return set(pd.to_datetime([x["open_date"] for x in t], utc=True))


def main() -> None:
    df = pd.read_feather(FEATHER)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df[(df["date"] >= "2021-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
    op, hi, lo, cl = (df[c].to_numpy(float) for c in ("open", "high", "low", "close"))
    a = ma_atr(df).to_numpy(float)
    cd = cross_dir(df, 5, 20, "ema").to_numpy(float)
    yr = df["date"].dt.year.to_numpy()
    df["ret"] = np.log(df["close"]).diff()
    # дневные бары для ER / ADX
    day = df.set_index("date").resample("1D").agg({"open": "first", "high": "max", "low": "min", "close": "last"}).dropna()
    adx = ta.adx(day["high"], day["low"], day["close"], length=14)["ADX_14"]
    er = (day["close"].diff(20).abs() / day["close"].diff().abs().rolling(20).sum())
    # исходы всех крестов
    rows = []
    prev_t = None
    for t in range(len(df) - H - 1):
        d = cd[t]
        if d == 0.0 or not np.isfinite(a[t]) or a[t] <= 0:
            continue
        entry = op[t + 1]
        hh, ll = hi[t + 1:t + 1 + H], lo[t + 1:t + 1 + H]
        if d > 0:
            tp_h, sl_h = hh >= entry + TP * a[t], ll <= entry - SL * a[t]; end = (cl[t + H] - entry) / a[t]
        else:
            tp_h, sl_h = ll <= entry - TP * a[t], hh >= entry + SL * a[t]; end = (entry - cl[t + H]) / a[t]
        tp_i = int(np.argmax(tp_h)) if tp_h.any() else H + 1
        sl_i = int(np.argmax(sl_h)) if sl_h.any() else H + 1
        out = "tp" if tp_i < sl_i else ("sl" if sl_i <= H else "to")
        gap = (t - prev_t) if prev_t is not None else 999
        rows.append({"t": t, "date": df["date"].iloc[t], "open_date": df["date"].iloc[t + 1], "year": int(yr[t]),
                     "out": out, "end_atr": end if out == "to" else np.nan, "gap": gap})
        prev_t = t
    X = pd.DataFrame(rows)
    opens = {y: trade_opens("z8_z1_zec_e520_s3_h36", y) for y in YEARS}
    X["traded"] = [od in opens.get(y, set()) for od, y in zip(X["open_date"], X["year"])]

    print("=== профиль года ZEC 2h ===")
    print(f"{'год':>4} | {'старт→финиш':>14} | {'изм %':>6} | {'диап %':>6} | {'ATR/цена %':>10} | {'реал. вола %':>12} | {'ER20 мед':>8} | {'ADX14 мед':>9} | {'дней ADX>25':>11} | {'крестов':>7} | {'мед. интервал':>13} | {'пила ≤12 б':>10}")
    for y in YEARS:
        m = yr == y
        c = cl[m]; dy = day[day.index.year == y]
        atrp = np.nanmedian(a[m] / cl[m]) * 100
        rv = np.nanstd(df.loc[m, "ret"]) * np.sqrt(12 * 365) * 100
        xy = X[X.year == y]
        print(f"{y:>4} | {c[0]:7.2f}→{c[-1]:6.2f} | {(c[-1]/c[0]-1)*100:+6.1f} | {(c.max()/c.min()-1)*100:6.0f} | {atrp:10.2f} | {rv:12.0f} | "
              f"{er.loc[dy.index].median():8.2f} | {adx.loc[dy.index].median():9.1f} | {(adx.loc[dy.index] > 25).mean()*100:10.0f}% | {len(xy):7d} | {xy.gap.median():13.0f} | {(xy.gap <= 12).mean()*100:9.0f}%")

    print("\n=== исходы крестов при барьере 36 свечей: все кресты / кресты, достававшиеся слоту (сделки базы) ===")
    for y in YEARS:
        xy = X[X.year == y]; tr = xy[xy.traded]
        f = lambda s: f"tp {(s.out=='tp').mean()*100:4.1f}% sl {(s.out=='sl').mean()*100:4.1f}% to {(s.out=='to').mean()*100:4.1f}% (итог таймаута {s.end_atr.mean():+.2f} ATR), N {len(s)}"
        print(f"{y}: все — {f(xy)} | слот — {f(tr)}")

    print("\n=== кресты «после пилы» (≤ 12 баров от предыдущего) против изолированных, все кресты ===")
    for y in YEARS:
        xy = X[X.year == y]
        for lab, s in (("пила", xy[xy.gap <= 12]), ("изолир.", xy[xy.gap > 12])):
            print(f"{y} {lab:8s}: N {len(s):3d} tp {(s.out=='tp').mean()*100:4.1f}% sl {(s.out=='sl').mean()*100:4.1f}% to {(s.out=='to').mean()*100:4.1f}% таймаут {s.end_atr.mean():+.2f} ATR | доля слота {s.traded.mean()*100:3.0f}%")

    print("\n=== лонг/шорт кресты по годам: исходы (все кресты) ===")
    X["dir"] = ["long" if cd[t] > 0 else "short" for t in X["t"]]
    for y in YEARS:
        xy = X[X.year == y]
        print(f"{y}: " + " | ".join(f"{d}: N {len(s)} tp {(s.out=='tp').mean()*100:4.1f}% sl {(s.out=='sl').mean()*100:4.1f}% таймаут {s.end_atr.mean():+.2f} ATR" for d, s in xy.groupby("dir")))


if __name__ == "__main__":
    main()
