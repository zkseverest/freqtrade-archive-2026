"""
Grid 1h / 4h, часть 1, блок M (бриф `Grid_1h4h_Pairs26_2026-10.md` §2.6 M1 (б), M2 (в)): рыночная таблица ТФ по всем 36 парам и её запись в кэши пар.

build — таблица `out/ml_h/<ТФ><тег>/market_<ТФ>.feather` на сетке баров ТФ (date = начало бара; момент решения d = date + ТФ; только прошлое ≤ d):
  mk__br_setup      — доля пар с сетапом любого носителя на баре (m_any кэшей);
  mk__br_dn24       — доля пар с отрицательным ходом за 24 ч; mk__br_dn24_3atr — доля пар с ходом за 24 ч ниже −3 ATR14 своей пары;
  mk__ret24_mean / mk__ret24_disp — средний ход пар за 24 ч и разброс (СКО по парам), %;
  mk__btc_ret24_atr, mk__btc_atr_pct, mk__eth_ret24_atr — ход BTC / ETH за 24 ч в ATR14 и ATR % BTC;
  mk__corr72        — средняя попарная корреляция доходностей баров ТФ за 72 ч (оценка равной корреляции: (N·var(r̄)/mean(var_i) − 1)/(N − 1));
  mk__corr_spike    — mk__corr72 / его скользящая медиана за 30 дней;
  mk__open_pos      — число открытых позиций цепочки носителя (сделки стенда) в момент решения;
  mk__stops24       — число разных пар, закрытых стопом за 24 ч до решения;
  ref_pstop24       — правило «пауза после стопов»: −mk__stops24 (выше = лучше; abs:ref_pstop24:2.5 = вход, если стопов за 24 ч ≤ 2);
  y_sc24            — метка «стоп-кластер»: 1, если в следующие 24 ч после решения стопом закроются < 3 разных пар; 0 — ≥ 3 (выше = лучше); вне покрытия
                      сделками стенда — NaN.
Сделки — trades.feather прогона стенда носителя на 36 парах (годы 2021–2026; узел --node), стоп = reason == stop, выход = open + dur_h.
add — дописать колонки рыночной таблицы в кэш каждой пары по date (одинаковые для всех пар значения).
    GRID_TF=1h python analytics/runs/grid_range/gh_market.py build --trades analytics/runs/grid_range/out/h_7m1/trades.feather --node 0
    GRID_TF=1h python analytics/runs/grid_range/gh_market.py add
"""
from __future__ import annotations

import argparse
import os
import sys
import time
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gh_fl_select as fs  # noqa: E402

TF = fs.TF
TFH = int(TF[:-1])
DAY_BARS = 24 // TFH
# h·12 (16.10, находка блока P): close = open + dur_h — НАЧАЛО часа j, внутри которого сработал выход (dur_h = j − j0 в часах); выход известен только после закрытия
# этого часа. Признаки (стопы за 24 ч, открытые позиции, правило паузы) — по времени «известно» = close + 1 ч ≤ момента решения d (раньше: close ≤ d — заглядывание до 1 ч);
# метки стоп-кластера — стопы, случившиеся в [d, d + 24 ч): close ∈ [d, d + H) (раньше (d, d + H]).
KNOWN_NS = pd.Timedelta(hours=1).value


def _atr(df: pd.DataFrame, n: int = 14) -> pd.Series:
    h, l, c = df["high"], df["low"], df["close"]
    tr = pd.concat([h - l, (h - c.shift(1)).abs(), (l - c.shift(1)).abs()], axis=1).max(axis=1)
    return tr.rolling(n, min_periods=n).mean()


def build_extra(trades_path: str, node: int, name: str, cluster_n: int = 3, hours: int = 24) -> str:
    """Дополнительная метка рынка `y_<name>` (например sx24 — стопы цепочки 1h F1а на сетке 4h) + mk__stops24_x / ref_pstop24_x в существующую
    таблицу market_<ТФ>.feather (колонки базовой метки sc24 не меняются)."""
    path = os.path.join(fs.OUT, f"market_{TF}.feather")
    res = pd.read_feather(path)
    dates = pd.DatetimeIndex(pd.to_datetime(res["date"], utc=True)).as_unit("ns")
    tr = pd.read_feather(trades_path)
    tr = tr[tr["node"] == node].copy()
    tr["open"] = pd.to_datetime(tr["open"], utc=True)
    tr["close"] = tr["open"] + pd.to_timedelta(tr["dur_h"], unit="h")
    dn = (dates + pd.Timedelta(hours=TFH)).as_unit("ns").asi8
    st = tr[tr["reason"] == "stop"][["pair", "close"]]
    H = pd.Timedelta(hours=hours).value
    past = np.zeros(len(dn))
    fut = np.zeros(len(dn))
    for p, g in st.groupby("pair"):
        e = np.sort(g["close"].to_numpy().astype("datetime64[ns]").astype(np.int64))
        k = e + KNOWN_NS                                                  # момент, когда стоп известен
        past += (np.searchsorted(k, dn, side="right") - np.searchsorted(k, dn - H, side="right")) > 0
        fut += (np.searchsorted(e, dn + H, side="left") - np.searchsorted(e, dn, side="left")) > 0
    y = (fut < cluster_n).astype(float)
    t_first, t_last = tr["open"].min().value, tr["close"].max().value
    y[(dn < t_first) | (dn + H > t_last)] = np.nan
    res["mk__stops24_x"] = past
    res["ref_pstop24_x"] = -past
    res[f"y_{name}"] = y
    res.to_feather(path)
    ok = np.isfinite(y)
    return f"market_{TF} + y_{name}: сделок {len(tr)} (стопов {len(st)}); доля «кластер» {1 - np.nanmean(y):.3f} на {int(ok.sum())} барах → {path}"


def build(trades_path: str, node: int, cluster_n: int = 3, hours: int = 24) -> str:
    from target_lab.core.data import load_feather
    t0 = time.time()
    pairs = fs.pairs_present()
    closes, atrs, setups = {}, {}, {}
    for p in pairs:
        df = load_feather(fs.USERDATA, "binance", f"{p}/USDT:USDT", TF, "futures")
        closes[p] = df["close"].astype(float)
        atrs[p] = _atr(df)
        c = fs.load_cache(p, ["date", "m_any"])
        setups[p] = pd.Series(c["m_any"].to_numpy().astype(float), index=pd.DatetimeIndex(c["date"]))
    C = pd.DataFrame(closes).sort_index()
    C.index = pd.DatetimeIndex(C.index).as_unit("ns")
    grid = pd.date_range(C.index.min(), C.index.max(), freq=TF, tz="UTC").as_unit("ns")   # все времена — в нс (asi8 сравнивается со сделками)
    for dct in (atrs, setups):
        for k in dct:
            dct[k].index = pd.DatetimeIndex(dct[k].index).as_unit("ns")
    C = C.reindex(grid)
    A = pd.DataFrame(atrs).reindex(grid)
    S = pd.DataFrame(setups).reindex(grid)
    k24 = hours // TFH
    ret24 = C / C.shift(k24) - 1.0
    ret24_atr = (C - C.shift(k24)) / A.replace(0, np.nan)
    avail = C.notna()
    out = pd.DataFrame(index=grid)
    out["mk__br_setup"] = S.where(avail).mean(axis=1)
    out["mk__br_dn24"] = (ret24 < 0).where(ret24.notna()).mean(axis=1)
    out["mk__br_dn24_3atr"] = (ret24_atr < -3).where(ret24_atr.notna()).mean(axis=1)
    out["mk__ret24_mean"] = 100 * ret24.mean(axis=1)
    out["mk__ret24_disp"] = 100 * ret24.std(axis=1)
    for p, nm in (("BTC", "btc"), ("ETH", "eth")):
        if p in C.columns:
            out[f"mk__{nm}_ret24_atr"] = ret24_atr[p]
    if "BTC" in C.columns:
        out["mk__btc_atr_pct"] = A["BTC"] / C["BTC"]
    r = C.pct_change(fill_method=None)
    w = 72 // TFH
    rbar = r.mean(axis=1)
    n_av = r.notna().sum(axis=1).rolling(w, min_periods=w).mean()
    v_m = rbar.rolling(w, min_periods=w).var()
    v_i = r.rolling(w, min_periods=w).var().mean(axis=1)
    corr = (n_av * v_m / v_i.replace(0, np.nan) - 1.0) / (n_av - 1.0).replace(0, np.nan)
    out["mk__corr72"] = corr
    out["mk__corr_spike"] = corr / corr.rolling(30 * DAY_BARS, min_periods=10 * DAY_BARS).median()
    # сделки цепочки носителя: открытые позиции и стопы
    tr = pd.read_feather(trades_path)
    tr = tr[(tr["node"] == node) & tr["pair"].isin(pairs)].copy()
    tr["open"] = pd.to_datetime(tr["open"], utc=True)
    tr["close"] = tr["open"] + pd.to_timedelta(tr["dur_h"], unit="h")
    d = (grid + pd.Timedelta(hours=TFH)).as_unit("ns")              # моменты решения
    dn = d.asi8
    op = np.sort(tr["open"].to_numpy().astype("datetime64[ns]").astype(np.int64))
    cl = np.sort(tr["close"].to_numpy().astype("datetime64[ns]").astype(np.int64))
    # открыта к моменту d: вход раньше d и выход ещё не известен (close + 1 ч > d)
    out["mk__open_pos"] = (np.searchsorted(op, dn, side="left") - np.searchsorted(cl + KNOWN_NS, dn, side="right")).astype(float)
    st = tr[tr["reason"] == "stop"][["pair", "close"]]
    H = pd.Timedelta(hours=hours).value
    past = np.zeros(len(dn))
    fut = np.zeros(len(dn))
    for p, g in st.groupby("pair"):
        e = np.sort(g["close"].to_numpy().astype("datetime64[ns]").astype(np.int64))
        k = e + KNOWN_NS                                                  # момент, когда стоп известен
        # пара «застоплена» в окне, если хотя бы один её стоп стал известен в (d − 24 ч, d]
        past += (np.searchsorted(k, dn, side="right") - np.searchsorted(k, dn - H, side="right")) > 0
        # метка: стопы, случившиеся в [d, d + 24 ч)
        fut += (np.searchsorted(e, dn + H, side="left") - np.searchsorted(e, dn, side="left")) > 0
    out["mk__stops24"] = past
    out["ref_pstop24"] = -past
    # время решения — для рыночной головы (у голов пар группа time уже в пуле MR)
    out["mk__hour_sin"] = np.sin(2 * np.pi * d.hour / 24.0)
    out["mk__hour_cos"] = np.cos(2 * np.pi * d.hour / 24.0)
    out["mk__dow_sin"] = np.sin(2 * np.pi * d.dayofweek / 7.0)
    out["mk__dow_cos"] = np.cos(2 * np.pi * d.dayofweek / 7.0)
    y = (fut < cluster_n).astype(float)
    t_first, t_last = tr["open"].min().value, min(tr["close"].max().value, grid[-1].value)
    y[(dn < t_first) | (dn + H > t_last)] = np.nan
    out["y_sc24"] = y
    out.index.name = "date"
    res = out.reset_index()
    path = os.path.join(fs.OUT, f"market_{TF}.feather")
    res.to_feather(path)
    ok = res["y_sc24"].notna()
    return (f"market_{TF}: {len(res)} баров, пар {len(pairs)}, сделок носителя {len(tr)} (стопов {len(st)}); y_sc24 доля «кластер» "
            f"{1 - res.loc[ok, 'y_sc24'].mean():.3f} на {int(ok.sum())} барах; {time.time() - t0:.0f} с → {path}")


def add() -> List[str]:
    m = pd.read_feather(os.path.join(fs.OUT, f"market_{TF}.feather"))
    m["date"] = pd.to_datetime(m["date"], utc=True)
    m = m.set_index("date")
    m.index = pd.DatetimeIndex(m.index).as_unit("ns")
    msgs = []
    for p in fs.pairs_present():
        path = os.path.join(fs.OUT, fs.CACHE, f"{p}.feather")
        d = pd.read_feather(path)
        dd = pd.DatetimeIndex(pd.to_datetime(d["date"], utc=True)).as_unit("ns")
        mm = m.reindex(dd)
        for c in m.columns:
            d[c] = mm[c].to_numpy(dtype=np.float32)
        d.to_feather(path)
        msgs.append(f"{p}: + {len(m.columns)} колонок рынка")
    return msgs


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["build", "add"])
    ap.add_argument("--trades", default=None)
    ap.add_argument("--node", type=int, default=0)
    ap.add_argument("--cache", default=None)
    ap.add_argument("--name", default="sc24", help="sc24 — основная метка (новая таблица); иное имя (sx24) — дополнительная метка в существующую таблицу")
    a = ap.parse_args()
    if a.cache:
        fs.CACHE = a.cache
    if a.cmd == "build":
        print(build(a.trades, a.node) if a.name == "sc24" else build_extra(a.trades, a.node, a.name))
    else:
        for s in add():
            print(s)


if __name__ == "__main__":
    main()
