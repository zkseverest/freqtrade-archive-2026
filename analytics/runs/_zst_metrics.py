#!/usr/bin/env python3
"""Свип супертренда ZEC 2h (22.10.2026): метрики по конфигам zst_* + контроли (docker VPS-2, pandas). Функции маржи / DD / K2′ — `_m2h_t4v4_metrics.py`.
Дополнительно: средняя прибыльная / убыточная сделка IS (USDT), доля выходов st_flip, причины выхода. Выход analytics/runs/m2h/zl/zst_metrics.csv"""
import importlib.util, csv, re
from pathlib import Path
import numpy as np, pandas as pd
spec = importlib.util.spec_from_file_location("t4m", "/freqtrade/analytics/runs/_m2h_t4v4_metrics.py"); m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
_d = pd.read_feather("/freqtrade/zldata/binance/futures/ZEC_USDT_USDT-1h-futures.feather"); _d["date"] = pd.to_datetime(_d["date"], utc=True)
_C = _d.drop_duplicates("date").set_index("date")["close"].sort_index(); m.close_1h = lambda: _C
ZD = Path("/freqtrade/backtest_results/m2h/m2h"); OUT = Path("/freqtrade/analytics/runs/m2h/zl")
IS = (2022, 2023, 2024, 2025)
import sys
PAT = sys.argv[1] if len(sys.argv) > 1 else "zst_*"                       # маска конфигов (zst_* / zs2_* / zs7_* / zsA_*)
EXTRA = sys.argv[2].split(",") if len(sys.argv) > 2 else ["zl_m_B_k1_c7_L3"]   # контроли / справки
OUTN = sys.argv[3] if len(sys.argv) > 3 else "zst_metrics.csv"
names = sorted({re.sub(r"_20\d\d\.zip$", "", p.name) for p in ZD.glob(f"{PAT}_20??.zip")}) + EXTRA
rows = []
for nm in names:
    by = {y: (m.load(ZD / f"{nm}_{y}.zip") or []) for y in (*IS, 2026)}
    miss = [y for y in by if not (ZD / f"{nm}_{y}.zip").exists()]
    r = {"cfg": nm, "missing": miss}; r.update(m.metrics(by, IS))
    T = [t for y in IS for t in by[y]]; p = np.array([float(t["profit_abs"]) for t in T])
    r["win_avg"] = round(float(p[p > 0].mean()), 2) if (p > 0).any() else float("nan")
    r["loss_avg"] = round(float(p[p <= 0].mean()), 2) if (p <= 0).any() else float("nan")
    r["wr"] = round(100 * float((p > 0).mean()), 1) if len(p) else float("nan")
    ex = pd.Series([t["exit_reason"] for t in T]).value_counts()
    r["st_flip_pct"] = round(100 * ex.get("st_flip", 0) / max(len(T), 1), 1)
    r["exits"] = "; ".join(f"{k} {v}" for k, v in ex.items())
    r["bars_avg"] = round(float(np.mean([(pd.Timestamp(t["close_date"]) - pd.Timestamp(t["open_date"])).total_seconds() / 7200 for t in T])), 1) if T else float("nan")
    rows.append(r)
keys = sorted({k for r in rows for k in r}, key=lambda k: (k != "cfg", k))
with open(OUT / OUTN, "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); [w.writerow(r) for r in rows]
print(f"строк {len(rows)}; без zip: {sum(1 for r in rows if r['missing'])}")
