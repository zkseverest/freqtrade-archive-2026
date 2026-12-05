"""
Grid-Range m3 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §10): общие функции разбора результатов freqtrade — сделки из zip, занятая маржа и число позиций
по ордерам (точная ступенчатая функция: нога + стоимость ордера ÷ плечо, частичный выход освобождает долю стейка), дневной P&L по дню закрытия, просадка с датами, PF.
"""
from __future__ import annotations

import json
import zipfile
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

IS_YEARS = (2022, 2023, 2024, 2025)
T_IS0 = pd.Timestamp("2022-01-01", tz="UTC")
T_IS1 = pd.Timestamp("2026-01-01", tz="UTC")
STOP_REASONS = ("stop_loss", "trailing_stop_loss", "liquidation")


def load_ft(paths: List[str] | str) -> Tuple[pd.DataFrame, Dict]:
    """Сделки одного или нескольких zip freqtrade (части складываются) и статистика стратегии первого zip."""
    if isinstance(paths, str):
        paths = paths.split("+")
    parts, s0 = [], None
    for path in paths:
        with zipfile.ZipFile(path) as zf:
            main = next(n for n in zf.namelist() if n.endswith(".json") and n.startswith("backtest-result-") and n.count("_") == 1)
            st = json.loads(zf.read(main))
        s = st["strategy"][next(iter(st["strategy"]))]
        s0 = s0 or s
        parts.append(pd.DataFrame(s["trades"]))
    tr = pd.concat(parts, ignore_index=True)
    if tr.empty:
        return tr, s0
    tr["open"] = pd.to_datetime(tr["open_timestamp"], unit="ms", utc=True)
    tr["close"] = pd.to_datetime(tr["close_timestamp"], unit="ms", utc=True)
    tr["year"] = tr["close"].dt.year
    tr["side"] = np.where(tr["is_short"], -1, 1)
    tr["pb"] = tr["pair"].str.split("/").str[0]
    tr["is_stop"] = tr["exit_reason"].isin(STOP_REASONS)
    return tr.sort_values(["close", "pair"]).reset_index(drop=True), s0


def margin_events(tr: pd.DataFrame) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """События маржи и позиций по ордерам сделок: (время нс, Δмаржа, Δпозиций). Нога: + стоимость ÷ плечо; частичный выход: − стейк × доля объёма;
    закрытие сделки: остаток стейка → 0, позиция − 1."""
    t_l: List[int] = []
    m_l: List[float] = []
    p_l: List[int] = []
    for r in tr.itertuples(index=False):
        lev = float(getattr(r, "leverage", 1.0) or 1.0)
        orders = sorted([o for o in (r.orders or []) if o.get("order_filled_timestamp")], key=lambda o: o["order_filled_timestamp"])
        stake, amt = 0.0, 0.0
        t_open = int(r.open_timestamp) * 1_000_000
        t_close = int(r.close_timestamp) * 1_000_000
        t_l.append(t_open)
        m_l.append(0.0)
        p_l.append(1)
        for o in orders:
            ts = int(o["order_filled_timestamp"]) * 1_000_000
            a = float(o.get("filled") or o.get("amount") or 0.0)
            px = float(o.get("safe_price") or o.get("average") or o.get("price") or 0.0)
            cost = float(o.get("cost") or a * px)
            if o.get("ft_is_entry"):
                d = cost / lev
                stake += d
                amt += a
            else:
                if amt <= 0:
                    continue
                d = -stake * min(1.0, a / amt)
                stake += d
                amt -= a
            t_l.append(ts)
            m_l.append(d)
            p_l.append(0)
        if abs(stake) > 1e-12:
            t_l.append(t_close)
            m_l.append(-stake)
            p_l.append(0)
        t_l.append(t_close)
        m_l.append(0.0)
        p_l.append(-1)
    return np.array(t_l, dtype=np.int64), np.array(m_l), np.array(p_l)


def step_series(t: np.ndarray, dm: np.ndarray, dp: np.ndarray) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Ступенчатые ряды маржи и позиций после каждого момента (одновременные события складываются; выход раньше входа в тот же момент)."""
    order = np.lexsort((dp, t))                      # в один момент: сначала закрытия (−1), потом прочее
    t, dm, dp = t[order], dm[order], dp[order]
    m, p = np.cumsum(dm), np.cumsum(dp)
    last = np.r_[t[1:] != t[:-1], True]               # значение после всех событий момента
    return t[last], m[last], p[last]


def peaks(tr: pd.DataFrame, t0: Optional[pd.Timestamp] = None, t1: Optional[pd.Timestamp] = None) -> Tuple[float, int]:
    """Пик занятой маржи и пик числа позиций (по ордерам) в окне [t0, t1)."""
    if tr.empty:
        return 0.0, 0
    t, m, p = step_series(*margin_events(tr))
    sel = np.ones(len(t), dtype=bool)
    if t0 is not None:
        sel &= t >= t0.value
    if t1 is not None:
        sel &= t < t1.value
    return (float(m[sel].max()), int(p[sel].max())) if sel.any() else (0.0, 0)


def peak_of_sum(trs: List[pd.DataFrame], t0: pd.Timestamp, t1: pd.Timestamp) -> Tuple[float, List[float]]:
    """Пик маржи суммы нескольких рядов сделок (события ордеров всех рядов на одной оси) и пики каждого в окне [t0, t1)."""
    ev = [margin_events(tr) for tr in trs if not tr.empty]
    each = [peaks(tr, t0, t1)[0] for tr in trs]
    if not ev:
        return 0.0, each
    t, m, p = step_series(np.concatenate([e[0] for e in ev]), np.concatenate([e[1] for e in ev]), np.concatenate([e[2] for e in ev]))
    sel = (t >= t0.value) & (t < t1.value)
    return (float(m[sel].max()) if sel.any() else 0.0), each


def daily(tr: pd.DataFrame, didx: pd.DatetimeIndex) -> pd.Series:
    """Дневной P&L по дню закрытия на календарной сетке."""
    s = tr.groupby(tr["close"].dt.floor("D"))["profit_abs"].sum() if len(tr) else pd.Series(dtype=float)
    return s.reindex(didx, fill_value=0.0)


def max_dd(d: pd.Series) -> Tuple[float, Optional[pd.Timestamp], Optional[pd.Timestamp]]:
    """Просадка дневной кривой (от 0): величина, дата пика, дата дна."""
    if d.empty:
        return 0.0, None, None
    c = d.cumsum()
    hi = c.cummax().clip(lower=0)
    dd = hi - c
    if dd.max() <= 0:
        return 0.0, None, None
    t_lo = dd.idxmax()
    t_hi = c[:t_lo].idxmax() if c[:t_lo].max() > 0 else d.index[0]
    return float(dd.max()), t_hi, t_lo


def pf(x: pd.Series) -> float:
    g, l_ = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return g / l_ if l_ > 0 else (float("inf") if g > 0 else float("nan"))
