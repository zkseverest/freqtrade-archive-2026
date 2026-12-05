#!/usr/bin/env python3
"""Трек ZEC — пре-скрин фильтров боковика (запрос пользователя 14.09.2026: «что добавить, чтобы не входить
в боковике»). Без ML и без freqtrade: все кресты e5/20 на ZEC 2h, исход при барьере 36 свечей (стоп 3 / тейк 6
ATR14, first-hit; таймаут — итог по закрытию в ATR), и СИМУЛЯЦИЯ ОДНОГО СЛОТА (позиция занята до выхода, как в
движке) — Σ в ATR по годам для базы и для каждого фильтра.

Фильтры — состояние на баре сигнала, все каузальные; пороги — скользящие перцентили за 365 дней (4380 баров),
чтобы не подбирать абсолютные уровни:
  adx14      < p        ADX14 на 2h ниже перцентиля (нет тренда)
  er20/er50  < p        efficiency ratio |Δclose_N| / Σ|Δclose| ниже перцентиля (пила)
  atrp       < p        ATR14/close ниже перцентиля (низкая вола; = vol_rank движка на 365 д)
  bbw        < p        ширина Боллинджера 20 ниже перцентиля (сжатие)
  chop14     > p        Choppiness Index 14 выше перцентиля (боковик)
  ribbon     < p        |EMA20 − EMA50| / ATR ниже перцентиля (ленты слиплись)
  dtrend     < p        дневная растянутость |EMA5d − EMA20d| / close ниже перцентиля (плоский дневной тренд;
                        зеркало `dtrend_gate max_q` движка)
  Плюс структурные варианты: only_long, slots=2 (два независимых слота).
Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_chop_prescreen.py
"""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd
import pandas_ta as ta

sys.path.insert(0, "/home/dev/trade")
from analytics.signals._ma_cross_core import atr as ma_atr, cross_dir, moving_average  # noqa: E402

FEATHER = "/home/dev/trade/user-data-ai/data/binance/futures/ZEC_USDT_USDT-2h-futures.feather"
YEARS = (2022, 2023, 2024, 2025, 2026)
IS = (2022, 2023, 2024, 2025)
H, SL, TP = 36, 3.0, 6.0
W = 4380          # 365 дней в барах 2h
PCTS = (0.2, 0.3, 0.4)


def rolling_pct(s: pd.Series) -> pd.Series:
    """Перцентиль текущего значения среди прошлых W баров (без текущего) — каузально."""
    return s.rolling(W, min_periods=W // 4).rank(pct=True).shift(1)


def main() -> None:
    df = pd.read_feather(FEATHER)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df[(df["date"] >= "2020-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
    op, hi, lo, cl = (df[c].to_numpy(float) for c in ("open", "high", "low", "close"))
    a = ma_atr(df).to_numpy(float)
    cd = cross_dir(df, 5, 20, "ema").to_numpy(float)
    yr = df["date"].dt.year.to_numpy()
    n = len(df)
    # ── индикаторы состояния ──
    adx = ta.adx(df["high"], df["low"], df["close"], length=14)["ADX_14"]
    er = lambda k: (df["close"].diff(k).abs() / df["close"].diff().abs().rolling(k).sum())
    atrp = pd.Series(a / cl)
    bb = ta.bbands(df["close"], length=20, std=2.0)
    bbw = (bb.iloc[:, 2] - bb.iloc[:, 0]) / bb.iloc[:, 1]
    chop = ta.chop(df["high"], df["low"], df["close"], length=14)
    e20, e50 = moving_average(df["close"], 20, "ema"), moving_average(df["close"], 50, "ema")
    ribbon = (e20 - e50).abs() / pd.Series(a)
    day = df.set_index("date")["close"].resample("1D").last().dropna()
    d5, d20 = day.ewm(span=5, adjust=False).mean(), day.ewm(span=20, adjust=False).mean()
    dtr = ((d5 - d20).abs() / day * 100.0)
    dtr_thr = {p: dtr.rolling(365, min_periods=90).quantile(p).shift(1) for p in PCTS}
    # дневное значение доступно со следующего дня
    dtr_avail = pd.DataFrame({"avail": (dtr.index + pd.Timedelta(days=1)).astype("datetime64[ns, UTC]"), "v": dtr.values,
                              **{f"thr{p}": dtr_thr[p].values for p in PCTS}}).sort_values("avail")
    left = pd.DataFrame({"date": df["date"].astype("datetime64[ns, UTC]")})   # единый dtype ключа (ms/us/ns)
    m = pd.merge_asof(left, dtr_avail, left_on="date", right_on="avail", direction="backward")
    STATE = {"adx14": rolling_pct(adx), "er20": rolling_pct(er(20)), "er50": rolling_pct(er(50)),
             "atrp": rolling_pct(atrp), "bbw": rolling_pct(bbw), "chop14": rolling_pct(chop), "ribbon": rolling_pct(ribbon)}
    dtr_low = {p: (m["v"] < m[f"thr{p}"]).to_numpy() for p in PCTS}

    # ── исходы всех крестов ──
    ev = []
    for t in range(n - H - 1):
        d = cd[t]
        if d == 0.0 or not np.isfinite(a[t]) or a[t] <= 0 or yr[t] < 2021:
            continue
        entry = op[t + 1]
        hh, ll = hi[t + 1:t + 1 + H], lo[t + 1:t + 1 + H]
        if d > 0:
            tp_h, sl_h = hh >= entry + TP * a[t], ll <= entry - SL * a[t]; end = (cl[t + H] - entry) / a[t]
        else:
            tp_h, sl_h = ll <= entry - TP * a[t], hh >= entry + SL * a[t]; end = (entry - cl[t + H]) / a[t]
        tp_i = int(np.argmax(tp_h)) if tp_h.any() else H + 1
        sl_i = int(np.argmax(sl_h)) if sl_h.any() else H + 1
        if tp_i < sl_i:
            val, exit_t = TP, t + 1 + tp_i
        elif sl_i <= H:
            val, exit_t = -SL, t + 1 + sl_i
        else:
            val, exit_t = float(np.clip(end, -SL, TP)), t + H
        ev.append((t, int(yr[t]), d, val - 0.06, exit_t))   # издержки ≈ 0.06 ATR (0.12 % при ATR ≈ 2 %)
    E = pd.DataFrame(ev, columns=["t", "year", "dir", "val", "exit_t"])

    def simulate(allow: np.ndarray | None, only_long: bool = False, slots: int = 1) -> dict:
        """Один (или k) слот: сделка берётся, если слот свободен и фильтр разрешает; занят до exit_t."""
        busy = [-1] * slots
        out = {y: [0.0, 0, 0] for y in YEARS}   # Σ ATR, N, тейков
        for t, y, d, val, ex in E.itertuples(index=False):
            if y not in out:
                continue
            if only_long and d < 0:
                continue
            if allow is not None and not bool(allow[t]):
                continue
            free = [i for i, b in enumerate(busy) if b <= t]
            if not free:
                continue
            busy[free[0]] = ex
            out[y][0] += val; out[y][1] += 1; out[y][2] += int(val > TP - 0.1)
        return out

    def line(name: str, r: dict, blocked: str = "") -> str:
        is_sum = sum(r[y][0] for y in IS); mn = min(r[y][0] for y in IS)
        return f"{name:28s} | ΣIS {is_sum:+7.1f} | min {mn:+7.1f} | " + " | ".join(f"{y}: {r[y][0]:+6.1f}/{r[y][1]:3d}" for y in YEARS) + (f" | блок {blocked}" if blocked else "")

    print("=== база (один слот), Σ в ATR по годам; ⚠ издержки 0.06 ATR/сделка, без 1h-детализации ===")
    base = simulate(None); print(line("база", base))
    print(line("только лонг", simulate(None, only_long=True)))
    print(line("два слота", simulate(None, slots=2)))
    print(line("два слота, только лонг", simulate(None, only_long=True, slots=2)))

    print("\n=== фильтры боковика: блокировать вход, когда состояние ниже/выше скользящего перцентиля за 365 д ===")
    rows = []
    for name, s in STATE.items():
        for p in PCTS:
            sp = s.to_numpy()
            if name == "chop14":
                allow = ~(sp > 1 - p)         # блок при chop выше (1−p)
            else:
                allow = ~(sp < p)             # блок при значении ниже p
            allow = np.where(np.isnan(sp), True, allow)
            r = simulate(allow)
            blocked = " ".join(f"{y}:{100 - r[y][1] / max(base[y][1], 1) * 100:.0f}%" for y in YEARS)
            rows.append((sum(r[y][0] for y in IS), min(r[y][0] for y in IS), line(f"{name} {'>' if name == 'chop14' else '<'} p{p}", r, blocked)))
    for p in PCTS:
        allow = ~dtr_low[p]; r = simulate(allow)
        blocked = " ".join(f"{y}:{100 - r[y][1] / max(base[y][1], 1) * 100:.0f}%" for y in YEARS)
        rows.append((sum(r[y][0] for y in IS), min(r[y][0] for y in IS), line(f"dtrend(день) < p{p}", r, blocked)))
    for _, _, l in sorted(rows, key=lambda x: -x[1]):
        print(l)
    print("\nблок = доля сделок базы, снятых фильтром, по годам. Сортировка по минимальному году IS.")


if __name__ == "__main__":
    main()
