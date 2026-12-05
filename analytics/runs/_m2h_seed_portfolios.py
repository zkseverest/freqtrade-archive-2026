#!/usr/bin/env python3
"""
§29.8 (18.09.2026): устойчивость к сиду конфигов ML-портфелей П1/П2/П3 фабрики MACross-2H (батчи r3fn1 — сид 42, r3seeds — 44/46).

По zip сделок `backtest_results/m2h/m2h/<конфиг>_<год>.zip`:
  1) таблица «конфиг × сид × год»: Σ USDT / PF / N, Σ IS 2022–2025, мин PF IS, 2026;
  2) портфели по сидам: пул сделок всех конфигов портфеля — Σ / PF / N / maxDD по годам, Σ IS, мин PF, макс. годовая просадка IS.
Контроль: сид 42 обязан воспроизвести `batch_reports/fn1_r3_portfolios.json`.
ЗАПУСК (VPS-2, docker): python _m2h_seed_portfolios.py [--seeds 42 44 46]
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd

ZDIR = Path("/freqtrade/backtest_results/m2h/m2h")
OUT = Path("/freqtrade/analytics/runs/m2h/batch_reports")
YEARS = (2022, 2023, 2024, 2025, 2026)
IS = (2022, 2023, 2024, 2025)
CFG = {"BCH": "bch_sv70", "DOT": "dot_sv70", "LTC": "ltc_sv50i", "IOTA": "iota_sv70", "SOL": "sol_sv70",
       "QTUM": "qtum_sv70", "HBAR": "hbar_sv50i", "BTC": "btc_sv50t25", "XLM": "xlm_sv50t25"}
PORT = {"П1": ["BCH", "DOT", "LTC", "IOTA"],
        "П2": ["BCH", "DOT", "LTC", "IOTA", "SOL", "QTUM", "HBAR", "BTC"],
        "П3": ["IOTA", "LTC", "DOT", "SOL", "XLM"]}


def name(pair: str, seed: int) -> str:
    return f"r3_fn1_{CFG[pair]}" if seed == 42 else f"r3s{seed}_fn1_{CFG[pair]}"


def trades(cfg: str, year: int) -> pd.DataFrame | None:
    z = ZDIR / f"{cfg}_{year}.zip"
    if not z.exists():
        return None
    with zipfile.ZipFile(z) as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        data = json.loads(f.read(nm))
    rows = [(t["close_timestamp"], t["profit_abs"]) for s in data["strategy"].values() for t in s["trades"]]
    return pd.DataFrame(rows, columns=["ts", "p"]).sort_values("ts").reset_index(drop=True)


def stats(df: pd.DataFrame) -> tuple[float, float, int, float]:
    p = df["p"].to_numpy(float)
    if not len(p):
        return 0.0, float("nan"), 0, 0.0
    w, l = p[p > 0].sum(), -p[p < 0].sum()
    eq = np.cumsum(p)
    dd = float((np.maximum.accumulate(np.r_[0.0, eq]) - np.r_[0.0, eq]).max())
    return float(p.sum()), float(w / l) if l > 0 else float("inf"), len(p), dd


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--seeds", type=int, nargs="+", default=[42, 44, 46])
    a = ap.parse_args()
    rows, prow = [], []
    for pair in CFG:
        for seed in a.seeds:
            r = {"пара": pair, "вариант": CFG[pair].split("_", 1)[1], "сид": seed}
            pfs, s_is = [], 0.0
            for y in YEARS:
                t = trades(name(pair, seed), y)
                if t is None:
                    r[str(y)] = "—"; continue
                s, pf, n, _ = stats(t)
                r[str(y)] = f"{s:+.0f} / {pf:.2f} / {n}"
                if y in IS:
                    pfs.append(pf); s_is += s
            r["Σ IS"] = round(s_is) if len(pfs) == 4 else None
            r["PF мин"] = round(min(pfs), 2) if len(pfs) == 4 else None
            rows.append(r)
    for pname, pairs in PORT.items():
        for seed in a.seeds:
            r = {"портфель": pname, "сид": seed}
            pfs, s_is, dds, ok = [], 0.0, [], True
            for y in YEARS:
                parts = [trades(name(p, seed), y) for p in pairs]
                if any(t is None for t in parts):
                    r[str(y)] = "—"; ok = False; continue
                s, pf, n, dd = stats(pd.concat(parts).sort_values("ts"))
                r[str(y)] = f"{s:+.0f} / {pf:.2f} / {n} / DD {dd:.0f}"
                if y in IS:
                    pfs.append(pf); s_is += s; dds.append(dd)
            if ok:
                r["Σ IS"], r["PF мин"], r["maxDD IS"] = round(s_is), round(min(pfs), 2), round(max(dds))
            prow.append(r)
    c, p = pd.DataFrame(rows), pd.DataFrame(prow)
    c.to_csv(OUT / "r3seeds_by_seed.csv", index=False)
    p.to_csv(OUT / "r3seeds_portfolios.csv", index=False)
    with pd.option_context("display.width", 300, "display.max_columns", 30):
        print("=== конфиг × сид × год (Σ / PF / N) ===\n" + c.fillna("").to_string(index=False))
        print("\n=== портфели по сидам (Σ / PF / N / maxDD года) ===\n" + p.fillna("").to_string(index=False))


if __name__ == "__main__":
    main()
