"""
Grid TF (фабрика Grid_TF_Compare, финальный отчёт бриф §8): (1) таблица «пара × ТФ» — для выбранных узлов: USDT/год, мин. PF по годам, N/год, DD по паре;
ранги пар по USDT/год внутри узла и согласованность рангов между ТФ (ρ Спирмена попарно); (2) бенчмарк B&H BTC / ETH по годам (доходность закрытие → закрытие года, %).
    python analytics/runs/grid_range/gt_final.py --nodes "1h-а К6_8+обл.100=t_7s_1:0" "2h К1=t_1_2:1" ... --out out/final/pair_tf [--bh BTC ETH]
"""
from __future__ import annotations

import argparse
import itertools
import os
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
DATA = "/home/dev/trade/user-data-ai/data/binance/futures"
PAIRS = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
YEARS = [2022, 2023, 2024, 2025]


def pf(x: pd.Series) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else (float("inf") if g > 0 else float("nan"))


def max_dd(close: pd.Series, pnl: pd.Series) -> float:
    if len(pnl) == 0:
        return 0.0
    d = pnl.groupby(close.dt.floor("D")).sum()
    idx = pd.date_range("2022-01-01", "2025-12-31", freq="D", tz="UTC")
    c = d.reindex(idx, fill_value=0.0).cumsum()
    return float((c.cummax().clip(lower=0) - c).max())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", nargs="+", required=True, help="метка=тег:номер узла")
    ap.add_argument("--out", required=True)
    ap.add_argument("--bh", nargs="*", default=["BTC", "ETH"])
    a = ap.parse_args()
    usd: Dict[str, pd.Series] = {}
    L: List[str] = ["#### Пара × ТФ: USDT/год · мин. PF по годам · N/год · DD (стенд slip 0.02 %, IS 2022–2025)", ""]
    hdr = "| пара | " + " | ".join(lab.split("=")[0] for lab in a.nodes) + " |"
    rows = {p: [] for p in PAIRS}
    for spec in a.nodes:
        lab, ref = spec.split("=", 1)
        tag, k = ref.split(":")
        t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        t = t[(t["node"] == int(k)) & t["pair"].isin(PAIRS) & t["year"].isin(YEARS)].copy()
        t["open"] = pd.to_datetime(t["open"], utc=True)
        s = {}
        for p in PAIRS:
            tp = t[t["pair"] == p]
            pfs = [pf(tp[tp["year"] == y]["pnl"]) for y in YEARS]
            close = tp["open"] + pd.to_timedelta(tp["dur_h"], unit="h")
            u = tp["pnl"].sum() / len(YEARS)
            s[p] = u
            mn = min(pfs) if len(tp) else float("nan")
            rows[p].append(f"{u:+.0f} · {mn:.2f} · {len(tp) / len(YEARS):.0f} · {max_dd(close, tp['pnl']):.0f}")
        usd[lab] = pd.Series(s)
    L += [hdr, "|---|" + "---|" * len(a.nodes)]
    for p in PAIRS:
        L.append(f"| {p} | " + " | ".join(rows[p]) + " |")
    L += ["", "В ячейке: USDT/год · мин. PF по годам · сделок/год · DD пары.", "", "#### Ранги пар по USDT/год (1 — лучшая) и согласованность рангов между узлами (ρ Спирмена)", ""]
    R = pd.DataFrame(usd)
    rk = R.rank(ascending=False).astype(int)
    L += ["| пара | " + " | ".join(R.columns) + " |", "|---|" + "---:|" * len(R.columns)]
    for p in PAIRS:
        L.append(f"| {p} | " + " | ".join(str(v) for v in rk.loc[p].values) + " |")
    L += ["", "| узел A | узел B | ρ |", "|---|---|---:|"]
    for x, y in itertools.combinations(R.columns, 2):
        L.append(f"| {x} | {y} | {R[x].rank().corr(R[y].rank()):+.2f} |")
    if a.bh:
        L += ["", "#### Бенчмарк: купить и держать (доходность за год, закрытие → закрытие, %)", "", "| актив | " + " | ".join(str(y) for y in YEARS + [2026]) + " |",
              "|---|" + "---:|" * (len(YEARS) + 1)]
        for b in a.bh:
            d = pd.read_feather(os.path.join(DATA, f"{b}_USDT_USDT-1h-futures.feather"))
            d["date"] = pd.to_datetime(d["date"], utc=True)
            c = d.set_index("date")["close"]
            cells = []
            for y in YEARS + [2026]:
                prev = c[c.index < pd.Timestamp(f"{y}-01-01", tz="UTC")]
                cur = c[c.index < pd.Timestamp(f"{y + 1}-01-01", tz="UTC")]
                cells.append(f"{100 * (cur.iloc[-1] / prev.iloc[-1] - 1):+.0f}" if len(prev) and len(cur) else "—")
            L.append(f"| {b} | " + " | ".join(cells) + " |")
        L.append("2026 — по 13.10.2026.")
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out + ".md", "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
