#!/usr/bin/env python3
"""Трек ZEC — пре-скрин фильтров боковика, часть 2 (замечания пользователя 14.09.2026 к §27.17):
  1) слипшиеся ленты бывают и в слабом тренде — важно выбрать НАПРАВЛЕНИЕ, а не факт переплетения;
  2) скользящий перцентиль за 365 дней ИНЕРТЕН: после волатильного 2022 в тихом 2023 входы остаются,
     а в 2024 фильтр пропускает всё.
Та же механика, что в `_m2h_zec_chop_prescreen.py` (все кресты e5/20 ZEC 2h, барьер 36 свечей,
стоп 3 / тейк 6 ATR14, один слот, Σ в ATR по годам, издержки 0.06 ATR). Семейства:
  F1 направление (знак), а не переплетение: крест только по знаку EMA20−EMA50 / наклона EMA50 /
     наклона EMA200 / дневного EMA5−EMA20 / недельного EMA5−EMA20 / положения над серединой 20-дн. канала;
     зеркальные «против» — контроль; «в сжатии — только по знаку» (ribbon < p0.3 ∧ знак);
  F2 неинертные пороги: абсолютные (ER20, |EMA20−EMA50|/ATR, ADX — безразмерные), короткие окна
     перцентиля 60/90 дней, отношение ATR14/ATR100 (сжатие/расширение волы), число крестов за 60 баров;
  F3 обратная связь по исходам (вне рынка после серии): пауза после k убыточных сделок подряд до
     первой «бумажной» прибыльной; эквити ниже своей SMA по n сделкам; последние 5 разрешённых
     крестов без тейка / ≥ 3 стопа;
  F4 освобождение слота: выход без прогресса (MFE < 1 ATR к бару 12/18), барьер 24 вместо 36.
Запуск на VPS-2 (docker, --cpus=1): python3 analytics/runs/_m2h_zec_chop_prescreen2.py
"""
from __future__ import annotations

import sys
from typing import Callable, Optional

import numpy as np
import pandas as pd
import pandas_ta as ta

sys.path.insert(0, "/home/dev/trade")
from analytics.signals._ma_cross_core import atr as ma_atr, cross_dir, moving_average  # noqa: E402

FEATHER = "/home/dev/trade/user-data-ai/data/binance/futures/ZEC_USDT_USDT-2h-futures.feather"
YEARS = (2022, 2023, 2024, 2025, 2026)
IS = (2022, 2023, 2024, 2025)
H, SL, TP = 36, 3.0, 6.0
COST = 0.06
W365, W90, W60 = 4380, 1080, 720


def rolling_pct(s: pd.Series, w: int) -> pd.Series:
    """Перцентиль текущего значения среди прошлых w баров (без текущего) — каузально."""
    return s.rolling(w, min_periods=w // 4).rank(pct=True).shift(1)


def daily_to_bars(dates: pd.Series, day_idx: pd.DatetimeIndex, cols: dict, lag: pd.Timedelta) -> pd.DataFrame:
    """Значения старшего ТФ доступны барам 2h с задержкой lag после начала периода (закрытие периода)."""
    m = pd.DataFrame({"avail": (day_idx + lag).astype("datetime64[ns, UTC]"), **{k: np.asarray(v) for k, v in cols.items()}}).sort_values("avail")
    left = pd.DataFrame({"date": dates.astype("datetime64[ns, UTC]")})
    return pd.merge_asof(left, m, left_on="date", right_on="avail", direction="backward")


def build_events(op: np.ndarray, hi: np.ndarray, lo: np.ndarray, cl: np.ndarray, a: np.ndarray, cd: np.ndarray, yr: np.ndarray,
                 horizon: int = H, np_k: Optional[int] = None, np_thr: float = 1.0) -> pd.DataFrame:
    """Исходы всех крестов: (t, год, dir, val в ATR за вычетом издержек, exit_t, out).
    np_k — выход без прогресса: если к закрытию бара np_k MFE < np_thr ATR и барьеры не тронуты — выход по закрытию."""
    ev = []
    n = len(cl)
    for t in range(n - horizon - 1):
        d = cd[t]
        if d == 0.0 or not np.isfinite(a[t]) or a[t] <= 0 or yr[t] < 2021:
            continue
        entry = op[t + 1]
        hh, ll = hi[t + 1:t + 1 + horizon], lo[t + 1:t + 1 + horizon]
        if d > 0:
            tp_h, sl_h = hh >= entry + TP * a[t], ll <= entry - SL * a[t]; end = (cl[t + horizon] - entry) / a[t]
            mfe = (hh - entry) / a[t]
        else:
            tp_h, sl_h = ll <= entry - TP * a[t], hh >= entry + SL * a[t]; end = (entry - cl[t + horizon]) / a[t]
            mfe = (entry - ll) / a[t]
        tp_i = int(np.argmax(tp_h)) if tp_h.any() else horizon + 1
        sl_i = int(np.argmax(sl_h)) if sl_h.any() else horizon + 1
        if np_k is not None and min(tp_i, sl_i) > np_k - 1 and mfe[:np_k].max() < np_thr:
            val = (cl[t + np_k] - entry) / a[t] * (1 if d > 0 else -1)
            ev.append((t, int(yr[t]), d, float(np.clip(val, -SL, TP)) - COST, t + np_k, "np"))
            continue
        if tp_i < sl_i:
            val, exit_t, out = TP, t + 1 + tp_i, "tp"
        elif sl_i <= horizon:
            val, exit_t, out = -SL, t + 1 + sl_i, "sl"
        else:
            val, exit_t, out = float(np.clip(end, -SL, TP)), t + horizon, "to"
        ev.append((t, int(yr[t]), d, val - COST, exit_t, out))
    return pd.DataFrame(ev, columns=["t", "year", "dir", "val", "exit_t", "out"])


class Decider:
    """Состояние для F3: решает, реальная сделка или бумажная (слот занят в обоих случаях)."""

    def __init__(self, kind: str, k: int) -> None:
        self.kind, self.k = kind, k
        self.paused, self.streak = False, 0
        self.all_eq: list[float] = []      # эквити линии слота (реальные + бумажные)

    def real(self) -> bool:
        if self.kind == "pause":
            if self.paused:
                if self.all_eq and self.all_eq[-1] > 0:      # предыдущая бумажная сделка прибыльна → снова торгуем
                    self.paused, self.streak = False, 0
                    return True
                return False
            return True
        if self.kind == "ecf":                                  # equity-curve filter по линии слота
            if len(self.all_eq) < self.k:
                return True
            eq = np.cumsum(self.all_eq)
            return bool(eq[-1] > eq[-self.k:].mean())
        return True

    def after(self, real: bool, val: float) -> None:
        self.all_eq.append(val)
        if self.kind == "pause":
            if real:
                self.streak = self.streak + 1 if val < 0 else 0
                if self.streak >= self.k:
                    self.paused = True


def main() -> None:
    df = pd.read_feather(FEATHER)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df[(df["date"] >= "2020-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
    op, hi, lo, cl = (df[c].to_numpy(float) for c in ("open", "high", "low", "close"))
    a = ma_atr(df).to_numpy(float)
    cd = cross_dir(df, 5, 20, "ema").to_numpy(float)
    yr = df["date"].dt.year.to_numpy()
    n = len(df)
    # ── состояния 2h ──
    adx = ta.adx(df["high"], df["low"], df["close"], length=14)["ADX_14"]
    er20 = df["close"].diff(20).abs() / df["close"].diff().abs().rolling(20).sum()
    atrp = pd.Series(a / cl)
    e20, e50, e200 = (moving_average(df["close"], k, "ema") for k in (20, 50, 200))
    ribbon = (e20 - e50).abs() / pd.Series(a)
    ribbon_sign = np.sign(e20 - e50).to_numpy()
    e50_slope = np.sign(e50 - e50.shift(10)).to_numpy()
    e200_slope = np.sign(e200 - e200.shift(20)).to_numpy()
    atr100 = pd.Series(a).rolling(100).mean(); atr50 = pd.Series(a).rolling(50).mean()
    vratio100 = (pd.Series(a) / atr100).to_numpy(); vratio50 = (pd.Series(a) / atr50).to_numpy()
    ncross60 = pd.Series((cd != 0).astype(float)).rolling(60).sum().shift(1).to_numpy()   # кресты до текущего бара
    # ── дневные / недельные ──
    dayc = df.set_index("date")["close"].resample("1D").last().dropna()
    dayh = df.set_index("date")["high"].resample("1D").max().dropna(); dayl = df.set_index("date")["low"].resample("1D").min().dropna()
    d5, d20 = dayc.ewm(span=5, adjust=False).mean(), dayc.ewm(span=20, adjust=False).mean()
    dmid = (dayh.rolling(20).max() + dayl.rolling(20).min()) / 2.0
    dd = daily_to_bars(df["date"], dayc.index, {"dsign": np.sign(d5 - d20), "dmid": dmid}, pd.Timedelta(days=1))
    wk = df.set_index("date")["close"].resample("W-MON", label="left", closed="left").last().dropna()
    w5, w20 = wk.ewm(span=5, adjust=False).mean(), wk.ewm(span=20, adjust=False).mean()
    ww = daily_to_bars(df["date"], wk.index, {"wsign": np.sign(w5 - w20)}, pd.Timedelta(days=7))
    dsign, wsign, dmid_b = dd["dsign"].to_numpy(), ww["wsign"].to_numpy(), dd["dmid"].to_numpy()

    E = build_events(op, hi, lo, cl, a, cd, yr)

    def simulate(events: pd.DataFrame, allow: Optional[np.ndarray] = None, decider: Optional[Decider] = None) -> dict:
        busy = -1
        out = {y: [0.0, 0, 0] for y in YEARS}
        for t, y, d, val, ex, _ in events.itertuples(index=False):
            if y not in out:                    # конвенция §27.17: сделки 2021 слот не занимают
                continue
            if allow is not None and not bool(allow[t]):
                continue
            if busy > t:
                continue
            busy = ex
            real = decider.real() if decider is not None else True
            if decider is not None:
                decider.after(real, val)
            if not real:
                continue
            out[y][0] += val; out[y][1] += 1; out[y][2] += int(val > TP - 0.1)
        return out

    base = simulate(E)

    def line(name: str, r: dict) -> str:
        is_sum = sum(r[y][0] for y in IS); mn = min(r[y][0] for y in IS)
        blocked = " ".join(f"{y}:{100 - r[y][1] / max(base[y][1], 1) * 100:.0f}%" for y in YEARS)
        return (f"{name:34s} | ΣIS {is_sum:+7.1f} | min {mn:+7.1f} | " +
                " | ".join(f"{y}: {r[y][0]:+6.1f}/{r[y][1]:3d}" for y in YEARS) + f" | снято {blocked}")

    def block(title: str, rows: list) -> None:
        print(f"\n=== {title} ===")
        for _, l in sorted(rows, key=lambda x: -x[0]):
            print(l)

    def add(rows: list, name: str, r: dict) -> None:
        rows.append((min(r[y][0] for y in IS), line(name, r)))

    def dir_allow(sign: np.ndarray, along: bool = True) -> np.ndarray:
        s = np.where(np.isnan(sign), 0.0, sign)
        ok = (cd * s > 0) if along else (cd * s < 0)
        return np.where(s == 0, True, ok)          # знак не определён → как без фильтра

    print("=== ZEC 2h, все кресты e5/20, один слот, Σ в ATR; ⚠ прокси без 1h-детализации, издержки 0.06 ATR ===")
    print(line("база", base))

    # ── F1 направление ──
    rows = []
    for nm, sg in (("EMA20−EMA50 (2h)", ribbon_sign), ("наклон EMA50/10 (2h)", e50_slope), ("наклон EMA200/20 (2h)", e200_slope),
                   ("дневной EMA5−EMA20", dsign), ("недельный EMA5−EMA20", wsign)):
        add(rows, f"по знаку: {nm}", simulate(E, dir_allow(sg, True)))
        add(rows, f"против: {nm}", simulate(E, dir_allow(sg, False)))
    pos = np.sign(cl - dmid_b); pos = np.where(np.isnan(pos), 0.0, pos)
    add(rows, "по знаку: над/под серединой 20-дн. канала", simulate(E, dir_allow(pos, True)))
    add(rows, "против: над/под серединой 20-дн. канала", simulate(E, dir_allow(pos, False)))
    rp365 = rolling_pct(ribbon, W365).to_numpy()
    sq = np.where(np.isnan(rp365), False, rp365 < 0.3)
    for nm, sg in (("наклон EMA50", e50_slope), ("дневной знак", dsign), ("недельный знак", wsign)):
        add(rows, f"сжатие<p0.3 → только по знаку {nm}", simulate(E, np.where(sq, dir_allow(sg, True), True)))
    block("F1 направление (знак), а не переплетение; «против» — зеркальный контроль", rows)

    # ── F2 неинертные пороги ──
    rows = []
    for thr in (0.15, 0.20, 0.25):
        add(rows, f"ER20 абс < {thr}", simulate(E, ~(er20.to_numpy() < thr)))
    for thr in (0.5, 0.75, 1.0):
        add(rows, f"|EMA20−EMA50|/ATR абс < {thr}", simulate(E, ~(ribbon.to_numpy() < thr)))
    for thr in (20, 25):
        add(rows, f"ADX14 абс < {thr}", simulate(E, ~(adx.to_numpy() < thr)))
    for nm, s in (("ribbon", ribbon), ("er20", er20), ("atrp", atrp)):
        for wn, w in (("60д", W60), ("90д", W90)):
            sp = rolling_pct(s, w).to_numpy()
            for p in (0.2, 0.3):
                add(rows, f"{nm} < p{p} окно {wn}", simulate(E, np.where(np.isnan(sp), True, ~(sp < p))))
    for nm, v in (("ATR14/ATR100", vratio100), ("ATR14/ATR50", vratio50)):
        for thr in (0.8, 0.9, 1.0):
            add(rows, f"{nm} < {thr} (вола сжимается)", simulate(E, np.where(np.isnan(v), True, ~(v < thr))))
    for k in (3, 4, 5):
        add(rows, f"крестов за 60 баров ≥ {k}", simulate(E, np.where(np.isnan(ncross60), True, ~(ncross60 >= k))))
    block("F2 неинертные пороги: абсолютные (безразмерные), окна 60/90 д, отношение ATR, счётчик крестов", rows)

    # ── F3 обратная связь по исходам ──
    rows = []
    for k in (2, 3):
        add(rows, f"пауза после {k} убытков подряд → до бумажной прибыли", simulate(E, decider=Decider("pause", k)))
    for k in (5, 10):
        add(rows, f"эквити слота ниже SMA{k} по сделкам → бумага", simulate(E, decider=Decider("ecf", k)))
    ex_sorted = np.sort(E["exit_t"].to_numpy()); order = np.argsort(E["exit_t"].to_numpy(), kind="stable")
    outs = E["out"].to_numpy()[order]
    allow_notp = np.ones(n, dtype=bool); allow_sl3 = np.ones(n, dtype=bool); allow_sl2 = np.ones(n, dtype=bool)
    for t in E["t"].to_numpy():
        i = int(np.searchsorted(ex_sorted, t, side="right"))
        last5 = outs[max(0, i - 5):i]
        if len(last5) == 5:
            allow_notp[t] = (last5 == "tp").any()
            allow_sl3[t] = (last5 == "sl").sum() < 3
            allow_sl2[t] = (last5 == "sl").sum() < 2
    add(rows, "последние 5 разрешённых крестов без тейка → блок", simulate(E, allow_notp))
    add(rows, "последние 5 разрешённых крестов: ≥ 3 стопа → блок", simulate(E, allow_sl3))
    add(rows, "последние 5 разрешённых крестов: ≥ 2 стопа → блок", simulate(E, allow_sl2))
    block("F3 обратная связь по исходам (вне рынка после серии)", rows)

    # ── F4 освобождение слота ──
    rows = []
    for k in (12, 18):
        for thr in (1.0, 1.5):
            Ek = build_events(op, hi, lo, cl, a, cd, yr, np_k=k, np_thr=thr)
            r = simulate(Ek)
            rows.append((min(r[y][0] for y in IS), line(f"выход без прогресса: MFE<{thr} ATR к бару {k}", r)))
    E24 = build_events(op, hi, lo, cl, a, cd, yr, horizon=24)
    r = simulate(E24); rows.append((min(r[y][0] for y in IS), line("барьер 24 свечи вместо 36", r)))
    block("F4 освобождение слота (не «не входить», а «не сидеть»); «снято» здесь = разница N со слотом базы", rows)

    # ── F5 чувствительность: окно × порог для лент и ER20; окно × k для счётчика крестов ──
    def cell(r: dict) -> str:
        return f"{sum(r[y][0] for y in IS):+5.0f}/{min(r[y][0] for y in IS):+4.0f}/{r[2023][0]:+4.0f}"

    for nm, s in (("|EMA20−EMA50|/ATR", ribbon), ("ER20", er20), ("ATR14/close", atrp)):
        print(f"\n=== F5 {nm} < p, блок; ячейка = ΣIS / мин год IS / 2023 (ATR) ===")
        wins = ((30, 360), (45, 540), (60, 720), (75, 900), (90, 1080), (120, 1440), (180, 2160), (365, 4380))
        ps = (0.15, 0.2, 0.25, 0.3, 0.35, 0.4)
        print(f"{'окно, дн':>9} | " + " | ".join(f"{'p' + str(p):>15}" for p in ps))
        for wd, w in wins:
            sp = rolling_pct(s, w).to_numpy()
            print(f"{wd:>9} | " + " | ".join(f"{cell(simulate(E, np.where(np.isnan(sp), True, ~(sp < p)))):>15}" for p in ps))
    print("\n=== F5 крестов за N баров ≥ k → блок; ячейка = ΣIS / мин год IS / 2023 ===")
    ks = (2, 3, 4, 5, 6)
    print(f"{'N баров':>9} | " + " | ".join(f"{'k' + str(k):>15}" for k in ks))
    for nb in (24, 36, 48, 60, 72, 96, 120):
        nc = pd.Series((cd != 0).astype(float)).rolling(nb).sum().shift(1).to_numpy()
        print(f"{nb:>9} | " + " | ".join(f"{cell(simulate(E, np.where(np.isnan(nc), True, ~(nc >= k)))):>15}" for k in ks))

    # ── F6 выделившиеся ячейки и их соседи — с долей снятых сделок по годам ──
    rows = []
    for nm, s, wd, w, p in (("ribbon", ribbon, 365, W365, 0.3), ("ribbon", ribbon, 365, W365, 0.35), ("ribbon", ribbon, 180, 2160, 0.3),
                            ("ribbon", ribbon, 60, W60, 0.25), ("ribbon", ribbon, 60, W60, 0.3), ("ribbon", ribbon, 60, W60, 0.35),
                            ("ribbon", ribbon, 45, 540, 0.3), ("ribbon", ribbon, 75, 900, 0.25), ("ribbon", ribbon, 75, 900, 0.3),
                            ("er20", er20, 90, W90, 0.25), ("er20", er20, 90, W90, 0.3), ("er20", er20, 365, W365, 0.25),
                            ("atrp", atrp, 75, 900, 0.35), ("atrp", atrp, 60, W60, 0.25), ("atrp", atrp, 45, 540, 0.2)):
        sp = rolling_pct(s, w).to_numpy()
        add(rows, f"{nm} < p{p} окно {wd}д", simulate(E, np.where(np.isnan(sp), True, ~(sp < p))))
    for nb, k in ((120, 4), (120, 5), (120, 6), (96, 5), (96, 6), (36, 4)):
        nc = pd.Series((cd != 0).astype(float)).rolling(nb).sum().shift(1).to_numpy()
        add(rows, f"крестов за {nb} баров ≥ {k}", simulate(E, np.where(np.isnan(nc), True, ~(nc >= k))))
    block("F6 выделившиеся ячейки и соседи — с долей снятых сделок", rows)


if __name__ == "__main__":
    main()
