"""
Grid-Range m2 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §9.5, предложения): портфель из двух узлов как двух ботов — по сделкам freqtrade 36 пар
(`backtest_results/grid/m2_n<№>_p{1,2,3}.zip`): корреляция дневного P&L (IS 2022–2025, день закрытия), Σ IS, maxDD IS (дневной реализованный P&L), пик маржи (Σ стейка
открытых сделок обоих узлов), доход на капитал (пик маржи + 2 × maxDD), мин. PF года, 2026.

    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m2_combo.py [--pairs 1:6 2:6 …]
Выход: out/m2/combo.md.
"""
from __future__ import annotations

import argparse
import os
import sys
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_digest import pf  # noqa: E402
from gl_m2_ftcheck import BT_DIR, OUT_DIR, load_ft  # noqa: E402

IS_YEARS = [2022, 2023, 2024, 2025]
DEFAULT = ["1:6", "1:9", "1:7", "2:6", "2:9", "2:7", "3:6", "3:9", "1:13", "6:9"]


def margin_peak(t: pd.DataFrame) -> float:
    """Пик Σ стейка открытых сделок (стейк сделки — итоговый с докупками, держится от входа до выхода)."""
    st = t["open"].values.astype("datetime64[ns]").astype(np.int64)
    en = t["close"].values.astype("datetime64[ns]").astype(np.int64)
    m = t["stake_amount"].values.astype(float)
    ev = np.concatenate([np.stack([st, m], 1), np.stack([en, -m], 1)])
    ev = ev[np.lexsort((ev[:, 1], ev[:, 0]))]
    return float(np.cumsum(ev[:, 1]).max()) if len(ev) else 0.0


def stats(t: pd.DataFrame) -> Dict:
    ti = t[t["year"].isin(IS_YEARS)]
    d = ti.groupby(ti["close"].dt.floor("D"))["profit_abs"].sum().sort_index().cumsum()
    dd = float((d.cummax().clip(lower=0) - d).max()) if len(d) else 0.0
    s = float(ti["profit_abs"].sum())
    mg = margin_peak(ti)
    t26 = t[t["year"] == 2026]
    return {"S": s, "DD": dd, "SDD": s / dd if dd else float("nan"), "PFmin": min(pf(ti.loc[ti["year"] == y, "profit_abs"]) for y in IS_YEARS),
            "margin": mg, "roc": 100.0 * s / len(IS_YEARS) / (mg + 2 * dd) if (mg + 2 * dd) else float("nan"), "S26": float(t26["profit_abs"].sum())}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", nargs="*", default=DEFAULT)
    a = ap.parse_args()
    nums = sorted({int(x) for p in a.pairs for x in p.split(":")})
    tr = {n: load_ft([os.path.join(BT_DIR, f"m2_n{n:02d}_p{k}.zip") for k in (1, 2, 3)]) for n in nums}
    daily = {n: t[t["year"].isin(IS_YEARS)].groupby(t["close"].dt.floor("D"))["profit_abs"].sum() for n, t in tr.items()}
    L = ["# Grid-Range m2 — портфель из двух узлов (два бота; сделки freqtrade 36 пар, IS 2022–2025, день закрытия)", "",
         "| узлы | корр. дневного P&L | Σ IS | мин. PF года | maxDD IS | Σ / DD | пик маржи | доход %/год | 2026 |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for n in nums:
        s = stats(tr[n])
        L.append(f"| № {n} | — | {s['S']:+.0f} | {s['PFmin']:.2f} | {s['DD']:.0f} | {s['SDD']:.1f} | {s['margin']:.0f} | {s['roc']:.1f} | {s['S26']:+.0f} |")
    for p in a.pairs:
        x, y = (int(v) for v in p.split(":"))
        dx, dy = daily[x], daily[y]
        idx = dx.index.union(dy.index)
        corr = float(np.corrcoef(dx.reindex(idx, fill_value=0.0), dy.reindex(idx, fill_value=0.0))[0, 1])
        s = stats(pd.concat([tr[x], tr[y]], ignore_index=True))
        L.append(f"| № {x} + № {y} | {corr:.2f} | {s['S']:+.0f} | {s['PFmin']:.2f} | {s['DD']:.0f} | {s['SDD']:.1f} | {s['margin']:.0f} | {s['roc']:.1f} | {s['S26']:+.0f} |")
    md = "\n".join(L)
    open(os.path.join(OUT_DIR, "m2", "combo.md"), "w").write(md)
    print(md)


if __name__ == "__main__":
    main()
