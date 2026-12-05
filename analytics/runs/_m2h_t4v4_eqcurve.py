#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 §15.3 — ряды эквити ключевых объектов OP при плече 3 / 5 / 10 для графиков итога v4: непрерывные прогоны (база, К3-вариант, A C1;
плечо 3 — `t4v2c_op_*`, 5 / 10 — `t4v4cL*_op_*`). Эквити по часам = закрытый P&L + открытые ноги по закрытию 1h (метод `_m2h_t4v4_metrics.dd_equity`), в выход — по дням (последний час дня).
Выход: `analytics/runs/m2h/t4v4/eqcurve.csv` (date, obj, lev, equity, closed).
Запуск (docker VPS-2, PYTHONPATH=/freqtrade/analytics/runs): python /freqtrade/analytics/runs/_m2h_t4v4_eqcurve.py
"""
from __future__ import annotations

import numpy as np
import pandas as pd

from _m2h_t4v4_metrics import CONT, L, ZD, close_1h, entries, load


def curve(T: list[dict], t0: pd.Timestamp, t1: pd.Timestamp) -> pd.DataFrame:
    hours = pd.date_range(t0, t1 - pd.Timedelta(hours=1), freq="1h", tz="UTC")
    n = len(hours)
    px = close_1h().reindex(hours).ffill().to_numpy(float)
    closed, unreal = np.zeros(n), np.zeros(n)
    h0, step = hours[0].value, 3_600 * 10 ** 9
    for t in T:
        o_ns, c_ns = int(t["open_timestamp"]) * 10 ** 6, int(t["close_timestamp"]) * 10 ** 6
        hc = (c_ns - h0) // step
        if 0 <= hc < n:
            closed[hc] += float(t["profit_abs"])
        a, b = max((o_ns - h0) // step, 0), min(hc, n)
        if b <= a:
            continue
        amt, cost = np.zeros(b - a), np.zeros(b - a)
        A = C = 0.0
        for ts, q, p, ent in entries(t):
            if ent:
                A, C = A + q, C + q * p
            elif A > 0:
                f = min(1.0, q / A)
                A, C = A - q, C * (1.0 - f)
            k = max((ts * 10 ** 6 - h0) // step - a, 0)
            if k < b - a:
                amt[k:], cost[k:] = A, C
        side = -1.0 if t["is_short"] else 1.0
        u = side * (amt * px[a:b] - cost)
        unreal[a:b] += np.where(np.isfinite(u), u, 0.0)
    df = pd.DataFrame({"equity": np.cumsum(closed) + unreal, "closed": np.cumsum(closed)}, index=hours)
    return df.resample("1D").last()


def main() -> None:
    parts = []
    for k, (src, cls, ref3) in CONT.items():
        t0 = pd.Timestamp("2023-01-01" if cls == "base" else "2024-01-01", tz="UTC")
        for lev in (3, 5, 10):
            name = ref3 if lev == 3 else f"t4v4cL{lev}_op_{k}"
            T = load(ZD / f"{name}_cont.zip")
            if T is None:
                continue
            d = curve(T, t0, pd.Timestamp("2026-10-01", tz="UTC"))
            d["obj"], d["lev"] = k, lev
            parts.append(d)
    out = pd.concat(parts).rename_axis("date").reset_index()
    out.to_csv(L / "eqcurve.csv", index=False)
    print(out.groupby(["obj", "lev"])["equity"].agg(["last", "min"]).round(0).to_string())


if __name__ == "__main__":
    main()
