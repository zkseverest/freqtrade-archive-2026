"""
Grid 1h / 4h, часть 1, блок M2 (бриф `agent/factory/briefs/Grid_1h4h_Pairs26_2026-10.md` §2.6): новые группы признаков пары на барах ТФ —
только прошлое относительно момента решения (закрытие бара ТФ: t + ТФ, сигнал исполняется с open следующего бара).

  htf__<ТФс>_*  — контекст старшего ТФ (1h → 4h и 1d; 4h → 1d и 1w): ресэмпл СВОИХ свечей (ошибка #20 — чужой ТФ из dataprovider запрещён),
                  в признак идёт только закрытый старший бар (время доступности = начало бара + длительность ≤ t + ТФ, merge_asof назад);
                  ret1 / ret5 в ATR14 старшего ТФ, ATR %, RSI14, позиция close в диапазоне 20 баров, наклон EMA20 за 3 бара и отклонение от EMA50 в ATR;
  mic__*        — только для 4h: микроструктура 1h внутри сигнального бара 4h (4 последних часа) и 8 часов: max |ход 1h| в ATR14 1h, хвосты
                  последнего часа, позиция close в диапазоне 4 часов, ход последнего часа и 8 часов в ATR 1h, импульс объёма (4 ч к среднему за 24 ч);
  fund__*       — фандинг пары: последняя ставка, изменение за 24 ч, сумма за 3 дня (файл `*-1h-funding_rate.feather`, известна в момент расчёта).
Все признаки безразмерные (ATR-нормировка, доли, ставки) — масштаб сравним между парами (#43).
Межпарные / рыночные признаки (`mk__*`) и метка стоп-кластера — `analytics/runs/grid_range/gh_market.py` (нужны все 36 пар).
"""
from __future__ import annotations

from typing import Dict, List

import numpy as np
import pandas as pd

HTF_OF: Dict[str, List[str]] = {"1h": ["4h", "1d"], "4h": ["1d", "1w"], "2h": ["8h", "1d"]}
_HOURS: Dict[str, int] = {"1h": 1, "2h": 2, "4h": 4, "8h": 8, "1d": 24, "1w": 168}
_WEEK_ORIGIN = pd.Timestamp("2018-01-01", tz="UTC")          # понедельник 00:00 UTC — недельные свечи Binance


def _ns(x):
    """Единица времени — нс (merge_asof требует одинаковой: свечи читаются в мс, производные — в мкс)."""
    if isinstance(x, pd.DatetimeIndex):
        return x.as_unit("ns")
    if isinstance(x, pd.Series):
        return x.dt.as_unit("ns")
    return x


def _asof(times: pd.DatetimeIndex, right: pd.DataFrame) -> pd.DataFrame:
    """merge_asof назад: строки right (колонка t — время доступности) на моменты times."""
    left = pd.DataFrame({"t": _ns(pd.DatetimeIndex(times))})
    r = right.copy()
    r["t"] = _ns(pd.DatetimeIndex(r["t"]))
    return pd.merge_asof(left, r.sort_values("t"), on="t", direction="backward")


def _atr(h: pd.Series, l: pd.Series, c: pd.Series, n: int = 14) -> pd.Series:
    tr = pd.concat([h - l, (h - c.shift(1)).abs(), (l - c.shift(1)).abs()], axis=1).max(axis=1)
    return tr.rolling(n, min_periods=n).mean()


def _rsi(c: pd.Series, n: int = 14) -> pd.Series:
    d = c.diff()
    up = d.clip(lower=0).ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    dn = (-d.clip(upper=0)).ewm(alpha=1.0 / n, adjust=False, min_periods=n).mean()
    rs = up / dn.replace(0, np.nan)
    return 100.0 - 100.0 / (1.0 + rs)


def _resample(df: pd.DataFrame, htf: str) -> pd.DataFrame:
    """Свечи старшего ТФ из свечей пары (индекс — начало бара, UTC); неполные бары (меньше баров ТФ, чем положено) отброшены."""
    rule = "7D" if htf == "1w" else htf.replace("h", "h").replace("d", "D")
    kw = {"origin": _WEEK_ORIGIN} if htf == "1w" else {"origin": "epoch"}
    g = df.resample(rule, label="left", closed="left", **kw)
    out = pd.DataFrame({"open": g["open"].first(), "high": g["high"].max(), "low": g["low"].min(), "close": g["close"].last(),
                        "volume": g["volume"].sum(), "_n": g["close"].count()})
    return out


def htf_features(df: pd.DataFrame, tf: str) -> pd.DataFrame:
    """Контекст старшего ТФ на барах ТФ `df` (индекс — начало бара ТФ, UTC)."""
    base_h = _HOURS[tf]
    decision = df.index + pd.Timedelta(hours=base_h)
    out = pd.DataFrame(index=df.index)
    for htf in HTF_OF[tf]:
        hh = _HOURS[htf]
        x = _resample(df, htf)
        need = hh // base_h
        x = x[x["_n"] >= need]
        a = _atr(x["high"], x["low"], x["close"])
        a_ = a.replace(0, np.nan)
        c = x["close"]
        ema20 = c.ewm(span=20, adjust=False, min_periods=20).mean()
        ema50 = c.ewm(span=50, adjust=False, min_periods=50).mean()
        lo20, hi20 = x["low"].rolling(20, min_periods=20).min(), x["high"].rolling(20, min_periods=20).max()
        f = pd.DataFrame({f"htf__{htf}_ret1_atr": (c - c.shift(1)) / a_,
                          f"htf__{htf}_ret5_atr": (c - c.shift(5)) / a_,
                          f"htf__{htf}_atr_pct": a / c,
                          f"htf__{htf}_rsi14": _rsi(c),
                          f"htf__{htf}_pos20": (c - lo20) / (hi20 - lo20).replace(0, np.nan),
                          f"htf__{htf}_ema20_slope": (ema20 - ema20.shift(3)) / a_,
                          f"htf__{htf}_dist_ema50": (c - ema50) / a_}, index=x.index)
        f.index = f.index + pd.Timedelta(hours=hh)                     # время доступности: закрытие старшего бара
        f = f.sort_index()
        r = f.reset_index()
        r = r.rename(columns={r.columns[0]: "t"})
        m = _asof(decision, r)
        for col in f.columns:
            out[col] = m[col].to_numpy(dtype=np.float64)
    return out


def micro_features(df_tf: pd.DataFrame, h1: pd.DataFrame, tf: str) -> pd.DataFrame:
    """Микроструктура 1h внутри бара ТФ (только для ТФ > 1h). h1 — свечи 1h пары (индекс — начало часа, UTC)."""
    out = pd.DataFrame(index=df_tf.index)
    k = _HOURS[tf]
    if k <= 1:
        return out
    h, l, c, o, v = (h1[x].astype(float) for x in ("high", "low", "close", "open", "volume"))
    a1 = _atr(h, l, c).replace(0, np.nan)
    r1 = (c - c.shift(1)).abs() / a1
    hi_k, lo_k = h.rolling(k, min_periods=k).max(), l.rolling(k, min_periods=k).min()
    rng = (h - l).replace(0, np.nan)
    f = pd.DataFrame({"mic__maxabs1h_atr": r1.rolling(k, min_periods=k).max(),
                      "mic__last_lowick": (np.minimum(o, c) - l) / rng,
                      "mic__last_upwick": (h - np.maximum(o, c)) / rng,
                      "mic__close_pos_k": (c - lo_k) / (hi_k - lo_k).replace(0, np.nan),
                      "mic__last1h_ret_atr": (c - c.shift(1)) / a1,
                      "mic__ret8h_atr": (c - c.shift(8)) / a1,
                      "mic__vol_imp": v.rolling(k, min_periods=k).sum() / (v.rolling(24, min_periods=24).sum() * k / 24.0).replace(0, np.nan)},
                     index=h1.index)
    # бар ТФ [t, t + k ч) → значения последнего часа t + (k − 1) ч (все часы бара закрыты к моменту решения t + k ч)
    idx = _ns(df_tf.index + pd.Timedelta(hours=k - 1))
    f.index = _ns(f.index)
    f = f.reindex(idx)
    for col in f.columns:
        out[col] = f[col].to_numpy(dtype=np.float64)
    return out


def funding_features(df_tf: pd.DataFrame, fund: pd.DataFrame, tf: str) -> pd.DataFrame:
    """Фандинг пары на барах ТФ: ставка, известная к моменту решения t + ТФ (последний расчёт ≤ решения), изменение за 24 ч, сумма за 3 дня."""
    out = pd.DataFrame(index=df_tf.index)
    col = "funding_rate" if "funding_rate" in fund.columns else "open"
    s = fund.set_index(pd.to_datetime(fund["date"], utc=True))[col].astype(float).sort_index()
    s = s[~s.index.duplicated(keep="last")]
    decision = df_tf.index + pd.Timedelta(hours=_HOURS[tf])

    rs = pd.DataFrame({"t": s.index, "r": s.to_numpy(dtype=np.float64)})
    cs = pd.DataFrame({"t": s.index, "c": s.cumsum().to_numpy(dtype=np.float64)})

    def at(times: pd.DatetimeIndex, right: pd.DataFrame, col: str) -> np.ndarray:
        return _asof(times, right)[col].to_numpy(dtype=np.float64)

    now = at(decision, rs, "r")
    prev = at(decision - pd.Timedelta(hours=24), rs, "r")
    out["fund__rate"] = now
    out["fund__chg24"] = now - prev
    out["fund__sum3d"] = at(decision, cs, "c") - at(decision - pd.Timedelta(days=3), cs, "c")
    return out
