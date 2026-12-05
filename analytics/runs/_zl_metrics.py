#!/usr/bin/env python3
"""ZEC 2h × плечо 3 / 5 / 10 × каденция ML 7 / 30 — метрики по годам (запрос пользователя 21.10.2026). docker VPS-2 (pandas), пути /freqtrade/...
Функции пика маржи, DD закрытых, DD эквити (по 1h закрытиям ZEC с открытыми ногами), K2 / K2′ — из `_m2h_t4v4_metrics.py` (эшелон 4) без изменений.
IS = 2022–2025 (как исследование ZEC §29), 2026 = 01.01–21.10. Выход: analytics/runs/m2h/zl/metrics.csv
Запуск: python /freqtrade/analytics/runs/_zl_metrics.py
"""
import importlib.util, csv
from pathlib import Path
import numpy as np
import pandas as pd

spec = importlib.util.spec_from_file_location("t4m", "/freqtrade/analytics/runs/_m2h_t4v4_metrics.py")
m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m)
_d = pd.read_feather("/freqtrade/zldata/binance/futures/ZEC_USDT_USDT-1h-futures.feather")
_d["date"] = pd.to_datetime(_d["date"], utc=True)
_C = _d.drop_duplicates("date").set_index("date")["close"].sort_index()
m.close_1h = lambda: _C                                    # DD эквити — по ZEC
ZD = Path("/freqtrade/backtest_results/m2h/m2h")
OUT = Path("/freqtrade/analytics/runs/m2h/zl"); OUT.mkdir(parents=True, exist_ok=True)
IS = (2022, 2023, 2024, 2025)
V = [("n0_base", "нет"), ("n3_hb72", "нет"), ("n1_intra", "нет"), ("n2_tr25", "нет"), ("n4_zbl_k5", "нет"), ("n5_zbl_k4", "нет")]
V += [(f"m_{x}_c{c}", "да") for x in ("B_k1", "B_k4", "A_k4", "A_k1", "A_k2", "A_k5", "B_k2", "B_k5") for c in (7, 14, 30)]
rows = []
for name, ml in V:
    for lev in (3, 5, 10):
        by = {}
        for y in (*IS, 2026):
            T = m.load(ZD / f"zl_{name}_L{lev}_{y}.zip")
            by[y] = T if T is not None else []
        r = {"variant": name, "ml": ml, "lev": lev, "missing": [y for y in by if not (ZD / f"zl_{name}_L{lev}_{y}.zip").exists()]}
        r.update(m.metrics(by, IS))
        T26 = by[2026]
        r["stake_avg"] = round(float(np.mean([float(t["stake_amount"]) for y in IS for t in by[y]])), 1) if any(by[y] for y in IS) else float("nan")
        r["DDeq26"] = round(m.dd_equity(T26, pd.Timestamp("2026-01-01", tz="UTC"), pd.Timestamp("2026-10-21", tz="UTC")), 2) if T26 else 0.0
        rows.append(r)
keys = sorted({k for r in rows for k in r}, key=lambda k: (k not in ("variant", "ml", "lev"), k))
with open(OUT / "metrics.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=keys); w.writeheader(); [w.writerow(r) for r in rows]
print(f"строк {len(rows)} → {OUT / 'metrics.csv'}; без zip: {sum(1 for r in rows if r['missing'])}")
