#!/usr/bin/env python3
"""
Трек ZEC 2h, этап 2: сводка свипа сайзинга с НОРМИРОВКОЙ на вложенный капитал (21.09.2026).

Сайзинг меняет размер ставки, а не набор сделок, поэтому Σ USDT сам по себе несопоставим между вариантами:
множитель 2.0 удваивает и прибыль, и требуемый капитал. Поэтому по zip сделок считаются:
  Σ USDT           — прибыль за год;
  Σ стейков        — сумма `stake_amount` всех сделок года (сколько капитала прошло через позиции);
  доход на стейк % — 100 · Σ USDT / Σ стейков (доходность единицы вложенного капитала, инвариант к плечу);
  maxDD USDT       — максимальная просадка кривой сделок года;
  maxDD / стейк %  — просадка, нормированная на СРЕДНИЙ стейк года (во сколько средних позиций обходится провал);
  PF, N            — профит-фактор и число сделок (N обязан совпасть с контролем `zsz_<A|B>_none`).

ЗАПУСК (VPS-2, docker): python _m2h_zsz_table.py [--batch zsz]
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ZDIR = Path("/freqtrade/backtest_results/m2h/m2h")
REPORTS = Path("/freqtrade/analytics/runs/m2h/batch_reports")
YEARS = (2022, 2023, 2024, 2025, 2026)
IS = (2022, 2023, 2024, 2025)


def trades(cfg: str, year: int) -> pd.DataFrame | None:
    z = ZDIR / f"{cfg}_{year}.zip"
    if not z.exists():
        return None
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    rows = [(t["close_timestamp"], t["profit_abs"], t.get("stake_amount", float("nan")))
            for s in d["strategy"].values() for t in s["trades"]]
    return pd.DataFrame(rows, columns=["ts", "p", "stake"]).sort_values("ts").reset_index(drop=True)


def stats(df: pd.DataFrame) -> dict:
    p = df["p"].to_numpy(float)
    st = df["stake"].to_numpy(float)
    if not len(p):
        return {}
    w, l = p[p > 0].sum(), -p[p < 0].sum()
    eq = np.cumsum(p)
    dd = float((np.maximum.accumulate(np.r_[0.0, eq]) - np.r_[0.0, eq]).max())
    s_st = float(np.nansum(st))
    return {"Σ": float(p.sum()), "PF": float(w / l) if l > 0 else float("inf"), "N": len(p),
            "Σстейк": s_st, "ср.стейк": float(np.nanmean(st)),
            "дох%": 100.0 * float(p.sum()) / s_st if s_st > 0 else float("nan"),
            "DD": dd, "DDотн": dd / float(np.nanmean(st)) if np.nanmean(st) > 0 else float("nan")}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--batch", default="zsz")
    a = ap.parse_args()
    rep = pd.read_csv(REPORTS / f"{a.batch}_report.csv")
    rows = []
    for cfg in rep["cfg"]:
        per = {y: stats(t) for y in YEARS if (t := trades(cfg, y)) is not None and len(t)}
        if not all(y in per for y in IS):
            continue
        s_is = sum(per[y]["Σ"] for y in IS)
        st_is = sum(per[y]["Σстейк"] for y in IS)
        pfs = [per[y]["PF"] for y in IS]
        rows.append({"cfg": cfg,
                     "Σ IS": round(s_is), "Σ стейков": round(st_is),
                     "доход на стейк %": round(100.0 * s_is / st_is, 2) if st_is else None,
                     "ср. стейк": round(float(np.mean([per[y]["ср.стейк"] for y in IS])), 1),
                     "PF мин": round(min(pfs), 2), "PF ср": round(float(np.mean(pfs)), 2),
                     "maxDD год": round(max(per[y]["DD"] for y in IS)),
                     "maxDD / ср.стейк": round(max(per[y]["DDотн"] for y in IS), 1),
                     "N/год": int(round(np.mean([per[y]["N"] for y in IS]))),
                     "2026 Σ": round(per[2026]["Σ"]) if 2026 in per else None,
                     "2026 дох%": round(per[2026]["дох%"], 2) if 2026 in per else None})
    df = pd.DataFrame(rows).sort_values("доход на стейк %", ascending=False)
    df.to_csv(REPORTS / f"{a.batch}_norm.csv", index=False)
    with pd.option_context("display.width", 320, "display.max_columns", 30):
        print(f"=== {a.batch}: сайзинг с нормировкой на вложенный капитал (сид 42, K=1) ===")
        print(df.to_string(index=False))
    print(f"\nCSV: {REPORTS}/{a.batch}_norm.csv")


if __name__ == "__main__":
    main()
