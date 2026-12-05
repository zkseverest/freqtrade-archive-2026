#!/usr/bin/env python3
"""Трек ZEC — проверка разметки СОСТОЯНИЯ РЫНКА по Пардо (14.09.2026, запрос пользователя: системный подход —
состояние как отдельная цель, отбор признаков деревом, а не ручной перебор порогов).

Шаг 0 перед ML: (а) в каком ex-post состоянии теряются деньги по годам; (б) насколько состояние персистентно
(прошлое окно → будущее окно) — это нижняя граница предсказуемости для любого детектора.

Состояние окна = две оси Пардо: НАПРАВЛЕННОСТЬ (efficiency ratio окна: |Δclose| / Σ|Δclose|) и АМПЛИТУДА
(диапазон окна (max H − min L) / ATR14 на его начале). Пороги — медианы по всему ряду 2021–2026 (это разметка
цели, не признак; каузальность не нужна). Четыре состояния:
  T+  тренд широкий (ER ≥ мед., диапазон ≥ мед.)     T−  тренд узкий
  S+  боковик широкий (пила с амплитудой)             S−  боковик узкий (штиль)
Плюс непрерывные: fwd_er, fwd_range_atr, fwd_chop (choppiness вперёд, как T33 future_chop).

Печатает по паре и горизонту H:
  1. доля баров в состояниях по годам (есть ли «год боковика»);
  2. кресты e5/20: исход барьера 36 (Σ ATR, tp %, N) по СОСТОЯНИЮ БУДУЩЕГО окна × год — где убыток;
  3. симуляция одного слота (как §27.17): Σ по состоянию будущего окна × год;
  4. персистентность: P(будущее состояние | прошлое состояние того же окна) по годам и lift к базовой доле;
     корреляция Спирмена прошлого ER/диапазона с будущим по годам.
Запуск на VPS-2 (docker, --cpus=1): python3 analytics/runs/_m2h_zec_state_expost.py --pairs ZEC DASH AVAX
"""
from __future__ import annotations

import argparse
import sys

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, "/home/dev/trade")
from analytics.signals._ma_cross_core import atr as ma_atr, cross_dir  # noqa: E402

DATA = "/home/dev/trade/user-data-ai/data/binance/futures/{p}_USDT_USDT-2h-futures.feather"
YEARS = (2022, 2023, 2024, 2025, 2026)
SL, TP, HB = 3.0, 6.0, 36
STATES = ("T+", "T-", "S+", "S-")


def window_stats(hi: np.ndarray, lo: np.ndarray, cl: np.ndarray, a: np.ndarray, h: int, forward: bool) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """ER, диапазон/ATR и choppiness окна длиной h: вперёд (t+1..t+h) или назад (t−h+1..t)."""
    n = len(cl)
    er = np.full(n, np.nan); rng = np.full(n, np.nan); chop = np.full(n, np.nan)
    tr = np.maximum(hi - lo, np.maximum(np.abs(hi - np.roll(cl, 1)), np.abs(lo - np.roll(cl, 1))))
    dc = np.abs(np.diff(cl, prepend=cl[0]))
    for t in range(h, n - h - 1):
        if forward:
            s, e = t + 1, t + 1 + h
            net = abs(cl[e - 1] - cl[t]); path = dc[s:e].sum()
        else:
            s, e = t - h + 1, t + 1
            net = abs(cl[t] - cl[s - 1]); path = dc[s:e].sum()
        rr = hi[s:e].max() - lo[s:e].min()
        er[t] = net / path if path > 0 else np.nan
        rng[t] = rr / a[t] if a[t] > 0 else np.nan
        chop[t] = 100 * np.log10(tr[s:e].sum() / rr) / np.log10(h) if rr > 0 else np.nan
    return er, rng, chop


def state_of(er: np.ndarray, rng: np.ndarray, er_med: float, rng_med: float) -> np.ndarray:
    st = np.full(len(er), "", dtype=object)
    ok = np.isfinite(er) & np.isfinite(rng)
    st[ok & (er >= er_med) & (rng >= rng_med)] = "T+"
    st[ok & (er >= er_med) & (rng < rng_med)] = "T-"
    st[ok & (er < er_med) & (rng >= rng_med)] = "S+"
    st[ok & (er < er_med) & (rng < rng_med)] = "S-"
    return st


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", nargs="+", default=["ZEC"])
    ap.add_argument("--horizons", nargs="+", type=int, default=[36, 72])
    a = ap.parse_args()
    for pair in a.pairs:
        try:
            df = pd.read_feather(DATA.format(p=pair))
        except Exception as e:  # noqa: BLE001
            print(f"\n##### {pair}: нет данных ({e})"); continue
        df["date"] = pd.to_datetime(df["date"], utc=True)
        df = df[(df["date"] >= "2020-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
        op, hi, lo, cl = (df[c].to_numpy(float) for c in ("open", "high", "low", "close"))
        atr = ma_atr(df).to_numpy(float)
        cd = cross_dir(df, 5, 20, "ema").to_numpy(float)
        yr = df["date"].dt.year.to_numpy()
        n = len(df)
        # исходы всех крестов при барьере HB (как §27.17)
        ev = {}
        for t in range(n - HB - 1):
            d = cd[t]
            if d == 0.0 or not np.isfinite(atr[t]) or atr[t] <= 0 or yr[t] < 2021:
                continue
            entry = op[t + 1]; hh, ll = hi[t + 1:t + 1 + HB], lo[t + 1:t + 1 + HB]
            if d > 0:
                tp_h, sl_h = hh >= entry + TP * atr[t], ll <= entry - SL * atr[t]; end = (cl[t + HB] - entry) / atr[t]
            else:
                tp_h, sl_h = ll <= entry - TP * atr[t], hh >= entry + SL * atr[t]; end = (entry - cl[t + HB]) / atr[t]
            tp_i = int(np.argmax(tp_h)) if tp_h.any() else HB + 1
            sl_i = int(np.argmax(sl_h)) if sl_h.any() else HB + 1
            if tp_i < sl_i:
                val, ex, out = TP, t + 1 + tp_i, "tp"
            elif sl_i <= HB:
                val, ex, out = -SL, t + 1 + sl_i, "sl"
            else:
                val, ex, out = float(np.clip(end, -SL, TP)), t + HB, "to"
            ev[t] = (int(yr[t]), val - 0.06, ex, out)
        for h in a.horizons:
            fer, frng, fchop = window_stats(hi, lo, cl, atr, h, forward=True)
            per, prng, pchop = window_stats(hi, lo, cl, atr, h, forward=False)
            m21 = yr >= 2021
            er_med, rng_med = float(np.nanmedian(fer[m21])), float(np.nanmedian(frng[m21]))
            fst, pst = state_of(fer, frng, er_med, rng_med), state_of(per, prng, er_med, rng_med)
            print(f"\n##### {pair}, окно H={h} баров ({h // 12} сут): медианы ER {er_med:.3f}, диапазон/ATR {rng_med:.2f}")
            print("1. доля баров по состояниям БУДУЩЕГО окна, % (T+ тренд широкий · T− тренд узкий · S+ пила широкая · S− штиль)")
            for y in YEARS:
                m = (yr == y) & (fst != "")
                print(f"   {y}: " + " · ".join(f"{s} {np.mean(fst[m] == s) * 100:4.1f}" for s in STATES) + f" | мед. fwd ER {np.nanmedian(fer[yr == y]):.3f}, диапазон/ATR {np.nanmedian(frng[yr == y]):.2f}, chop {np.nanmedian(fchop[yr == y]):.1f}")
            print("2. кресты e5/20 по состоянию БУДУЩЕГО окна: Σ ATR / tp % / N (барьер 36, все кресты)")
            for y in YEARS:
                cells = []
                for s in STATES:
                    ts = [t for t, e in ev.items() if e[0] == y and fst[t] == s]
                    if not ts:
                        cells.append(f"{s} —"); continue
                    vals = np.array([ev[t][1] for t in ts]); tps = np.mean([ev[t][3] == "tp" for t in ts]) * 100
                    cells.append(f"{s} {vals.sum():+6.1f} / {tps:4.1f}% / {len(ts):3d}")
                print(f"   {y}: " + " · ".join(cells))
            print("3. один слот (как §27.17): Σ ATR / N по состоянию будущего окна на баре сигнала")
            busy = -1; acc = {y: {s: [0.0, 0] for s in STATES + ("",)} for y in YEARS}
            for t in sorted(ev):
                y, val, ex, _ = ev[t]
                if y not in acc or busy > t:
                    continue
                busy = ex; acc[y][fst[t]][0] += val; acc[y][fst[t]][1] += 1
            for y in YEARS:
                print(f"   {y}: " + " · ".join(f"{s} {acc[y][s][0]:+6.1f}/{acc[y][s][1]:3d}" for s in STATES) + f" | всего {sum(v[0] for v in acc[y].values()):+6.1f}")
            print("4. персистентность: P(будущее S− или S+ | прошлое состояние) по годам; в скобках базовая доля; Спирмен прошлое→будущее ER / диапазон")
            for y in YEARS:
                m = (yr == y) & (fst != "") & (pst != "")
                base_s = np.mean(np.isin(fst[m], ["S-", "S+"])) * 100
                base_sm = np.mean(fst[m] == "S-") * 100
                parts = []
                for s in STATES:
                    mm = m & (pst == s)
                    if mm.sum() < 30:
                        parts.append(f"{s}: n<30"); continue
                    parts.append(f"{s}→S {np.mean(np.isin(fst[mm], ['S-', 'S+'])) * 100:4.1f} (S− {np.mean(fst[mm] == 'S-') * 100:4.1f})")
                r_er = spearmanr(per[m], fer[m]).correlation; r_rng = spearmanr(prng[m], frng[m]).correlation
                print(f"   {y}: база S {base_s:4.1f} (S− {base_sm:4.1f}) | " + " · ".join(parts) + f" | ρ ER {r_er:+.2f}, ρ диап. {r_rng:+.2f}")


if __name__ == "__main__":
    main()
