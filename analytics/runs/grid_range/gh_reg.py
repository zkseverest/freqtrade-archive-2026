"""
Grid 1h / 4h, часть 1 (фабрика Grid_1h4h_P1, h·0): регрессия «прогон на 36 парах ⊃ прогон части 0 на 10 парах».
Сделки нового прогона (trades.feather), ограниченные парами эталона, против сделок эталона (out/t_7s_*): узел нового → узел эталона;
сравнение DataFrame.equals после одинаковой сортировки (пара, узел, вход) — побайтное равенство всех колонок; плюс pairs.csv: N и Σ по паре × году.
    python analytics/runs/grid_range/gh_reg.py --new out/h_0r1 --ref out/t_7s_1 --map 0:0 1:1 [--pairs TRX ...]
"""
from __future__ import annotations

import argparse
import os
from typing import List

import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
P10: List[str] = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()


def p(path: str) -> str:
    """Путь относительно каталога grid_range (если не абсолютный)."""
    return path if os.path.isabs(path) else os.path.join(BASE, path)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--new", required=True)
    ap.add_argument("--ref", required=True)
    ap.add_argument("--map", nargs="+", required=True, help="узел_нового:узел_эталона")
    ap.add_argument("--pairs", nargs="*", default=P10)
    a = ap.parse_args()
    tn = pd.read_feather(os.path.join(p(a.new), "trades.feather"))
    tr = pd.read_feather(os.path.join(p(a.ref), "trades.feather"))
    pn = pd.read_csv(os.path.join(p(a.new), "pairs.csv"))
    pr = pd.read_csv(os.path.join(p(a.ref), "pairs.csv"))
    ok_all = True
    for m in a.map:
        kn, kr = (int(x) for x in m.split(":"))
        x = tn[(tn["node"] == kn) & tn["pair"].isin(a.pairs)].drop(columns=["node"])
        y = tr[(tr["node"] == kr) & tr["pair"].isin(a.pairs)].drop(columns=["node"])
        cols = [c for c in y.columns if c in x.columns]
        miss = sorted(set(y.columns) ^ set(x.columns))
        x = x[cols].sort_values(["pair", "open"], kind="mergesort").reset_index(drop=True)
        y = y[cols].sort_values(["pair", "open"], kind="mergesort").reset_index(drop=True)
        eq = x.equals(y)
        # pairs.csv: N и Σ по паре × году
        jn = pn[(pn["node"] == kn) & pn["pair"].isin(a.pairs)].set_index(["pair", "year"])
        jr = pr[(pr["node"] == kr) & pr["pair"].isin(a.pairs)].set_index(["pair", "year"])
        j = jn[["N", "sum"]].join(jr[["N", "sum"]], how="outer", lsuffix="_new", rsuffix="_ref")
        bad = j[(j["N_new"] != j["N_ref"]) | ((j["sum_new"] - j["sum_ref"]).abs() > 1e-9)]
        ok = eq and bad.empty and not miss
        ok_all &= ok
        print(f"узел {kn} ↔ эталон {kr}: сделок {len(x)} / {len(y)}, Σ {x['pnl'].sum():.6f} / {y['pnl'].sum():.6f}; trades {'равны' if eq else 'РАЗЛИЧАЮТСЯ'}; "
              f"pairs.csv строк {len(j)}, расхождений {len(bad)}" + (f"; колонки только в одном: {miss}" if miss else ""))
        if not bad.empty:
            print(bad.head(10).to_string())
    print("REG_OK" if ok_all else "REG_DIFF")


if __name__ == "__main__":
    main()
