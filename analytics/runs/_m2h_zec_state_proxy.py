#!/usr/bin/env python3
"""MACross-2H §27.19, этап 5 (прокси): детектор S как гейт в симуляции одного слота (как §27.17) + плацебо.

Для CSV детектора (date, regime_bad_prob — ex-ante p(S) помесячного walk-forward) и порогов: не входить на кресте,
если p(S) на баре сигнала > порога. Σ в ATR по годам, доля снятых сделок; плацебо — розыгрыши случайных флагов
(перцентиль Σ IS и мин года детектора среди розыгрышей).

ВАЖНО (исправление 14.09.2026, §27.19.4): плацебо блокирует случайные КРЕСТЫ в том же количестве, что детектор в
этом году. В первой версии доля выравнивалась по всем барам, а детектор флагует кресты реже остальных баров
(§27.19.3) — плацебо снимало больше сделок, чем детектор, и сравнение шло не при равной доле.
Запуск на VPS-2 (docker, --cpus=2): python3 analytics/runs/_m2h_zec_state_proxy.py --csv <stem>.csv --thr 0.4 0.5 0.6
"""
from __future__ import annotations

import argparse
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.signals._ma_cross_core import atr as ma_atr, cross_dir  # noqa: E402

FEATHER = "/home/dev/trade/user-data-ai/data/binance/futures/ZEC_USDT_USDT-2h-futures.feather"
YEARS = (2022, 2023, 2024, 2025, 2026)
IS = (2022, 2023, 2024, 2025)
H, SL, TP = 36, 3.0, 6.0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--thr", nargs="+", type=float, default=[0.4, 0.5, 0.6])
    ap.add_argument("--draws", type=int, default=1000)
    a = ap.parse_args()
    df = pd.read_feather(FEATHER)
    df["date"] = pd.to_datetime(df["date"], utc=True).astype("datetime64[ns, UTC]")
    df = df[(df["date"] >= "2020-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
    det = pd.read_csv(a.csv); det["date"] = pd.to_datetime(det["date"], utc=True).astype("datetime64[ns, UTC]")
    p = df[["date"]].merge(det, on="date", how="left")["regime_bad_prob"].to_numpy(float)
    op, hi, lo, cl = (df[c].to_numpy(float) for c in ("open", "high", "low", "close"))
    atr = ma_atr(df).to_numpy(float); cd = cross_dir(df, 5, 20, "ema").to_numpy(float); yr = df["date"].dt.year.to_numpy()
    ev = []
    for t in range(len(df) - H - 1):
        d = cd[t]
        if d == 0.0 or not np.isfinite(atr[t]) or atr[t] <= 0 or yr[t] < 2022:
            continue
        entry = op[t + 1]; hh, ll = hi[t + 1:t + 1 + H], lo[t + 1:t + 1 + H]
        if d > 0:
            tp_h, sl_h = hh >= entry + TP * atr[t], ll <= entry - SL * atr[t]; end = (cl[t + H] - entry) / atr[t]
        else:
            tp_h, sl_h = ll <= entry - TP * atr[t], hh >= entry + SL * atr[t]; end = (entry - cl[t + H]) / atr[t]
        tp_i = int(np.argmax(tp_h)) if tp_h.any() else H + 1
        sl_i = int(np.argmax(sl_h)) if sl_h.any() else H + 1
        val, ex = (TP, t + 1 + tp_i) if tp_i < sl_i else ((-SL, t + 1 + sl_i) if sl_i <= H else (float(np.clip(end, -SL, TP)), t + H))
        ev.append((t, int(yr[t]), val - 0.06, ex))
    E = np.array(ev, dtype=object)

    def simulate(block: np.ndarray) -> dict:
        busy = -1; out = {y: [0.0, 0] for y in YEARS}
        for t, y, val, ex in E:
            if y not in out or block[t] or busy > t:
                continue
            busy = ex; out[y][0] += val; out[y][1] += 1
        return out

    base = simulate(np.zeros(len(df), bool))
    fmt = lambda r: f"ΣIS {sum(r[y][0] for y in IS):+6.1f} | мин {min(r[y][0] for y in IS):+6.1f} | " + " | ".join(f"{y}: {r[y][0]:+6.1f}/{r[y][1]:3d}" for y in YEARS)  # noqa: E731
    print("база                 | " + fmt(base))
    rng = np.random.default_rng(7)
    is_cross = cd != 0
    for thr in a.thr:
        flag = np.isfinite(p) & (p > thr)
        r = simulate(flag)
        # доля флагов СРЕДИ КРЕСТОВ (именно она определяет, сколько сделок снимается)
        shares = {y: float(np.mean(flag[(yr == y) & is_cross])) for y in YEARS}
        n_flag = {y: int(np.sum(flag & (yr == y) & is_cross)) for y in YEARS}
        # плацебо: столько же случайных КРЕСТОВ, сколько флагует детектор в этом году
        sums, mins = np.zeros(a.draws), np.zeros(a.draws)
        for k in range(a.draws):
            pl = np.zeros(len(df), bool)
            for y in YEARS:
                idx = np.flatnonzero((yr == y) & is_cross)
                if n_flag[y] and len(idx) >= n_flag[y]:
                    pl[rng.choice(idx, size=n_flag[y], replace=False)] = True
            rp = simulate(pl); sums[k] = sum(rp[y][0] for y in IS); mins[k] = min(rp[y][0] for y in IS)
        s_is, m_is = sum(r[y][0] for y in IS), min(r[y][0] for y in IS)
        print(f"p(S) > {thr:.3f}           | " + fmt(r) + f" | снято сделок " + "/".join(f"{100 - r[y][1] / max(base[y][1], 1) * 100:.0f}%" for y in YEARS)
              + f" | флагов среди крестов " + "/".join(f"{shares[y] * 100:.0f}" for y in YEARS)
              + f" | плацебо: ΣIS pct {float((sums < s_is).mean() * 100):.0f} (p50 {np.median(sums):+.1f}, p95 {np.percentile(sums, 95):+.1f}), мин год pct {float((mins < m_is).mean() * 100):.0f}")


if __name__ == "__main__":
    main()
