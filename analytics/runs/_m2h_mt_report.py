#!/usr/bin/env python3
"""
Сводка батча `mt` (движок freqtrade) — выход по слому быстрой EMA после доли тейка, ZEC 2h (25.09.2026).

По zip `backtest_results/m2h/m2h/mt_<носитель>_k4_<вариант>_<год>.zip` считает для каждого носителя ×
варианта × года: N, Σ USDT, PF, Σ стейков и доход на вложенный капитал (100·Σ/Σ стейков), maxDD кривой
сделок, причины выхода; Δ к контролю `ctl` того же носителя и года; оценку этапа 1 (фиксированные входы,
`maturn/carrier_year_variant.csv`) для того же варианта — чтобы видеть вклад эффекта слота.
Проверки стенда: `ctl` против исходных zip (`zcb_A_k4`, `zcb_B_k4`, `zbl_k4`) и `chk` против `ctl` —
посделочно бит-в-бит.

ЗАПУСК (VPS-2): docker run --rm -v /root/freqtrade-ai:/w -w /w --entrypoint python3 <образ> \
    analytics/runs/_m2h_mt_report.py [--out analytics/runs/m2h/maturn]
"""
from __future__ import annotations

import argparse
import json
import os
import zipfile
from collections import Counter

import numpy as np
import pandas as pd

ROOT = "/w"
ZDIR = os.path.join(ROOT, "backtest_results", "m2h", "m2h")
YEARS = [2022, 2023, 2024, 2025, 2026]
IS = [2022, 2023, 2024, 2025]
CARR = {"A": "zcb_A_k4", "B": "zcb_B_k4", "bl": "zbl_k4"}
VARS = ["ctl", "notp", "a09", "a08f", "a09f", "s09", "s10", "s09f", "s08f"]
STAGE1 = {"notp": "notp", "a09": "add_a0.9_t0_b∞-∞", "s09": "solo_a0.9_t0_b∞-∞", "s10": "solo_a1_t0_b∞-∞",
          "a08f": "add_a0.8_t0.1_b0.4-∞", "a09f": "add_a0.9_t0.05_b0.6-∞",
          "s09f": "solo_a0.9_t0.3_b0.6-∞", "s08f": "solo_a0.8_t0.3_b0.3-0.6"}
DESC = {"ctl": "контроль (как в прогоне комбо)", "notp": "тейк снят, правила нет",
        "a09": "add: взвод 0.9, любой слом", "a08f": "add: 0.8, после ≤ −0.1, до ≥ 0.4",
        "a09f": "add: 0.9, после ≤ −0.05, до ≥ 0.6", "s09": "solo: взвод 0.9, любой слом",
        "s10": "solo: взвод 1.0, любой слом", "s09f": "solo: 0.9, после ≤ −0.3, до ≥ 0.6",
        "s08f": "solo: 0.8, после ≤ −0.3, до 0.3–0.6"}


def trades(path: str) -> list[dict]:
    """Сделки первой стратегии zip; [] если файла нет."""
    if not os.path.exists(path):
        return []
    with zipfile.ZipFile(path) as zf:
        name = next(n for n in zf.namelist() if n.endswith(".json") and not n.endswith("config.json"))
        d = json.loads(zf.read(name))
    return list(d["strategy"].values())[0]["trades"]


def keyset(t: list[dict]) -> set[tuple]:
    """Посделочный ключ сверки (как `_m2h_zip_compare.py`)."""
    return {(r["pair"], r["open_date"], r["close_date"], bool(r.get("is_short")), round(float(r["profit_abs"]), 4))
            for r in t}


def metrics(t: list[dict]) -> dict:
    """N, Σ, PF, Σ стейков, доход на стейк %, maxDD, причины выхода."""
    if not t:
        return dict(n=0, s=np.nan, pf=np.nan, stakes=np.nan, ret=np.nan, dd=np.nan, reasons="")
    p = np.array([float(r["profit_abs"]) for r in sorted(t, key=lambda r: r["close_date"])])
    st = sum(float(r.get("max_stake_amount") or r["stake_amount"]) for r in t)
    gl = -p[p < 0].sum()
    eq = np.cumsum(p)
    dd = float((np.maximum.accumulate(np.concatenate([[0.0], eq]))[1:] - eq).max())
    rc = Counter(r["exit_reason"] for r in t)
    short = {"take_profit": "tp", "trailing_stop_loss": "sl", "time_barrier": "tb", "maturn": "mt",
             "force_exit": "fe"}
    return dict(n=len(p), s=float(p.sum()), pf=float(p[p > 0].sum() / gl) if gl > 0 else np.inf,
                stakes=st, ret=100 * float(p.sum()) / st if st else np.nan, dd=dd,
                reasons=" ".join(f"{short.get(k, k)}{v}" for k, v in sorted(rc.items())))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="analytics/runs/m2h/maturn")
    args = ap.parse_args()
    out = os.path.join(ROOT, args.out)

    print("=== Проверки стенда ===")
    for car, src in CARR.items():
        for y in YEARS:
            c = trades(os.path.join(ZDIR, f"mt_{car}_k4_ctl_{y}.zip"))
            o = trades(os.path.join(ZDIR, f"{src}_{y}.zip"))
            msg = f"ctl {car} {y} против {src}: " + ("нет zip" if not c else
                                                     ("OK бит-в-бит" if keyset(c) == keyset(o) else
                                                      f"РАСХОЖДЕНИЕ ({len(c)} / {len(o)} сделок, общих {len(keyset(c) & keyset(o))})"))
            if car != "bl":
                k = trades(os.path.join(ZDIR, f"mt_{car}_k4_chk_{y}.zip"))
                msg += " · chk против ctl: " + ("нет zip" if not k else
                                                ("OK бит-в-бит" if keyset(k) == keyset(c) else "РАСХОЖДЕНИЕ"))
            print(msg)

    s1 = None
    p1 = os.path.join(out, "carrier_year_variant.csv")
    if os.path.exists(p1):
        s1 = pd.read_csv(p1).set_index(["carrier", "year", "variant"])

    rows = []
    for car, src in CARR.items():
        for v in VARS:
            for y in YEARS:
                m = metrics(trades(os.path.join(ZDIR, f"mt_{car}_k4_{v}_{y}.zip")))
                est = np.nan
                if s1 is not None and v in STAGE1 and (src, y, STAGE1[v]) in s1.index:
                    est = float(s1.loc[(src, y, STAGE1[v]), "delta"])
                rows.append(dict(car=car, var=v, year=y, est1=est, **m))
    df = pd.DataFrame(rows)
    ctl = df[df["var"] == "ctl"].set_index(["car", "year"])
    df["d"] = df.apply(lambda r: r["s"] - ctl.loc[(r["car"], r["year"]), "s"], axis=1)
    df["dpf"] = df.apply(lambda r: r["pf"] - ctl.loc[(r["car"], r["year"]), "pf"], axis=1)
    df.to_csv(os.path.join(out, "mt_engine_by_year.csv"), index=False)

    print("\n=== Движок: носитель × вариант × год — Σ USDT / PF / N · Δ к контролю (оценка этапа 1) ===")
    for car in CARR:
        print(f"\n— носитель {car} ({CARR[car]}) —")
        print("вариант | " + " | ".join(str(y) for y in YEARS) + " | Σ IS 22–25 | Δ Σ IS | PF мин IS | 2026 | Δ 2026 | доход на стейк IS % | DD IS макс | причины (все годы)")
        for v in VARS:
            s = df[(df["car"] == car) & (df["var"] == v)].set_index("year")
            if s["n"].sum() == 0:
                print(f"{v} | нет данных")
                continue
            cells = []
            for y in YEARS:
                r = s.loc[y]
                if r["n"] == 0:
                    cells.append("—")
                    continue
                c = f"{r['s']:+.0f} / {r['pf']:.2f} / {int(r['n'])}"
                if v != "ctl":
                    c += f" · Δ {r['d']:+.0f}" + (f" ({r['est1']:+.0f})" if not np.isnan(r["est1"]) else "")
                cells.append(c)
            si = s.loc[IS]
            rs = Counter()
            for y in YEARS:
                for tok in str(s.loc[y, "reasons"]).split():
                    k = tok.rstrip("0123456789")
                    rs[k] += int(tok[len(k):])
            print(f"{v} ({DESC[v]}) | " + " | ".join(cells)
                  + f" | {si['s'].sum():+.0f} | {si['d'].sum():+.0f} | {si['pf'].min():.2f}"
                  + f" | {s.loc[2026, 's']:+.0f} | {s.loc[2026, 'd']:+.0f}"
                  + f" | {100 * si['s'].sum() / si['stakes'].sum():.2f} | {si['dd'].max():.0f}"
                  + " | " + " ".join(f"{k}{n}" for k, n in sorted(rs.items())))


if __name__ == "__main__":
    main()
