#!/usr/bin/env python3
"""Трек ZEC — диагностика 2023 по сделкам (решение пользователя 14.09.2026, п.1): что именно теряется.

По каждому конфигу (исправленный стенд, zip `backtest_results/m2h/m2h/<cfg>_<год>.zip`) и году:
  • разложение Σ по причинам выхода (stop_loss / take_profit / time_barrier / …): N, Σ, средний R, WR;
  • R-единицы: 1R = |open_rate − initial_stop_loss_abs| × amount (риск стопа 3 ATR в деньгах);
  • таймауты: сколько из них «отдали» ход — MFE ≥ 1R, но закрылись ≤ 0 (упущенный тейк-контур);
  • лонг / шорт; помесячно 2023;
  • для ML-точки против контроля: сделки контроля, которые вето оставило / сняло, и новые (слот), их Σ в 2023.
Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_diag2023.py --zips /freqtrade/backtest_results/m2h/m2h
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

YEARS = (2022, 2023, 2024, 2025, 2026)
CFGS = [("z8_z1_zec_e520_s3_h36", "база без ML", None),
        ("z8_z3_zec_emvo4_none", "EmV без ML", None),
        ("z9_cmp_eth14_n_q80", "ETH-14 вето q0.8, без EmV", "z8_z1_zec_e520_s3_h36"),
        ("z9_cmp_sl14_n_q50", "sl14 вето q0.5, без EmV", "z8_z1_zec_e520_s3_h36"),
        ("z9_cmp_slB14_n_q70", "slB14 вето q0.7, без EmV", "z8_z1_zec_e520_s3_h36"),
        ("z8_z6_zec_e_sv_q50", "sl14 вето q0.5 + EmV", "z8_z3_zec_emvo4_none")]


def load(zdir: Path, cfg: str, year: int) -> pd.DataFrame:
    z = zdir / f"{cfg}_{year}.zip"
    if not z.exists():
        return pd.DataFrame()
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    t = pd.DataFrame(list(d["strategy"].values())[0]["trades"])
    if t.empty:
        return t
    t["open_date"] = pd.to_datetime(t["open_date"], utc=True)
    t["year"] = year
    risk = (t["open_rate"] - t["initial_stop_loss_abs"]).abs() * t["amount"]      # 1R в деньгах
    t["R"] = t["profit_abs"] / risk.replace(0, np.nan)
    d = np.where(t["is_short"], -1.0, 1.0)
    t["mfe_R"] = np.where(t["is_short"], (t["open_rate"] - t["min_rate"]), (t["max_rate"] - t["open_rate"])) * t["amount"] / risk
    t["mae_R"] = np.where(t["is_short"], (t["max_rate"] - t["open_rate"]), (t["open_rate"] - t["min_rate"])) * t["amount"] / risk
    t["side"] = np.where(t["is_short"], "short", "long")
    t["hours"] = t["trade_duration"] / 60.0
    return t


def by_reason(t: pd.DataFrame) -> str:
    g = t.groupby("exit_reason").agg(N=("profit_abs", "size"), Σ=("profit_abs", "sum"), R=("R", "mean"),
                                     WR=("profit_abs", lambda s: (s > 0).mean()), ч=("hours", "mean"))
    return " · ".join(f"{k}: N {int(r.N)} Σ {r.Σ:+.0f} R̄ {r.R:+.2f} WR {r.WR:.2f} {r.ч:.0f}ч" for k, r in g.iterrows())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    a = ap.parse_args()
    zdir = Path(a.zips)
    T = {cfg: {y: load(zdir, cfg, y) for y in YEARS} for cfg, _, _ in CFGS}

    print("=== 1. Разложение по причинам выхода, по годам ===")
    for cfg, label, _ in CFGS:
        print(f"\n--- {label} ({cfg})")
        for y in YEARS:
            t = T[cfg][y]
            if t.empty:
                continue
            print(f"{y}: N {len(t)} Σ {t.profit_abs.sum():+.0f} | {by_reason(t)}")

    print("\n=== 2. Таймауты: отданный ход (MFE ≥ 1R, итог ≤ 0) и распределение MFE, по годам (база и EmV) ===")
    for cfg, label, _ in CFGS[:2]:
        print(f"\n--- {label}")
        for y in YEARS:
            t = T[cfg][y]
            if t.empty:
                continue
            to = t[t.exit_reason == "time_barrier"]
            gb = to[(to.mfe_R >= 1.0) & (to.profit_abs <= 0)]
            print(f"{y}: таймаутов {len(to)} Σ {to.profit_abs.sum():+.0f} | MFE≥1R и итог≤0: {len(gb)} (Σ {gb.profit_abs.sum():+.0f}, "
                  f"средний MFE {gb.mfe_R.mean() if len(gb) else 0:.2f}R) | MFE таймаутов: p50 {to.mfe_R.median():.2f}R p75 {to.mfe_R.quantile(.75):.2f}R "
                  f"| стопы: MFE p50 {t[t.exit_reason=='stop_loss'].mfe_R.median():.2f}R, из них MFE≥1R {int((t[t.exit_reason=='stop_loss'].mfe_R>=1).sum())}")

    print("\n=== 3. Лонг / шорт по годам (база и EmV) ===")
    for cfg, label, _ in CFGS[:2]:
        print(f"\n--- {label}")
        for y in YEARS:
            t = T[cfg][y]
            if t.empty:
                continue
            g = t.groupby("side").agg(N=("profit_abs", "size"), Σ=("profit_abs", "sum"), WR=("profit_abs", lambda s: (s > 0).mean()))
            print(f"{y}: " + " · ".join(f"{k}: N {int(r.N)} Σ {r.Σ:+.0f} WR {r.WR:.2f}" for k, r in g.iterrows()))

    print("\n=== 4. 2023 помесячно (база): Σ / N / стопов / таймаутов ===")
    t = T["z8_z1_zec_e520_s3_h36"][2023]
    t["m"] = t.open_date.dt.month
    g = t.groupby("m").agg(Σ=("profit_abs", "sum"), N=("profit_abs", "size"),
                           стоп=("exit_reason", lambda s: (s == "stop_loss").sum()), таймаут=("exit_reason", lambda s: (s == "time_barrier").sum()))
    print(" | ".join(f"{m:02d}: {r.Σ:+.0f}/{int(r.N)} (с{int(r.стоп)} т{int(r.таймаут)})" for m, r in g.iterrows()))
    print("накопленно по кварталам:", [f"Q{q}: {t[t.m.isin(range(3*q-2, 3*q+1))].profit_abs.sum():+.0f}" for q in (1, 2, 3, 4)])

    print("\n=== 5. ML-вето против контроля: оставлено / снято / новые (слот), по годам ===")
    for cfg, label, ctrl in CFGS:
        if ctrl is None:
            continue
        print(f"\n--- {label}: контроль {ctrl}")
        for y in YEARS:
            m, c = T[cfg][y], T[ctrl][y]
            if m.empty or c.empty:
                continue
            key_m, key_c = set(m.open_date), set(c.open_date)
            kept = c[c.open_date.isin(key_m)]; removed = c[~c.open_date.isin(key_m)]; new = m[~m.open_date.isin(key_c)]
            rr = removed.groupby("exit_reason").profit_abs.agg(["size", "sum"])
            print(f"{y}: контроль N {len(c)} Σ {c.profit_abs.sum():+.0f} → оставлено {len(kept)} Σ {kept.profit_abs.sum():+.0f} | "
                  f"снято {len(removed)} Σ {removed.profit_abs.sum():+.0f} (" + ", ".join(f"{k} {int(v['size'])}/{v['sum']:+.0f}" for k, v in rr.iterrows()) +
                  f") | новые {len(new)} Σ {new.profit_abs.sum():+.0f} | ML Σ {m.profit_abs.sum():+.0f}")


if __name__ == "__main__":
    main()
