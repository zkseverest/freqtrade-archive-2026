#!/usr/bin/env python3
"""
x3: «фильтр — отбор или масштаб?» — средний исход сделки узла и того же носителя без фильтра по годам в USDT и в единицах ATR
(PnL / (номинал × ATR14 % на баре сигнала)). При фиксированном номинале стоп / тейк в ATR на волатильных барах стоят больше USDT:
фильтр по рангу волатильности или диапазону бара A увеличивает |PnL| сделки в обе стороны. Если в единицах ATR узел ≈ базе,
а в USDT отличается, — фильтр масштабирует годовой дрейф, а не отбирает лучшие входы.

Запуск: python3 analytics/runs/extrema/x3_diag_atr.py --data <dir> --nodes analytics/runs/extrema/nodes_x3.txt --out runs/extrema/stand/x3
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.extrema import extrema_stand as es  # noqa: E402


def trades_atr(packs: list, nd: dict) -> pd.DataFrame:
    _, tr = es.run_node(packs, nd, keep_trades=True)
    by = {P["pair"]: P for P in packs}
    atrp = np.array([by[p]["atr"][t] / by[p]["cl"][t] for p, t in zip(tr["pair"], tr["t"])])
    tr["atr_pct"] = atrp
    tr["r_atr"] = tr["pnl"] / (es.NOTIONAL * atrp)
    return tr


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--nodes", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    nodes = [es.parse_node(x) for x in es.read_nodes("@" + a.nodes)]
    md = ["# x3: фильтр — отбор или масштаб? Узел против того же носителя без фильтра (тот же выход), по годам\n",
          "Ячейка: средний PnL сделки USDT · средний в единицах ATR (PnL / (300 × ATR % сигнала)) · медиана ATR % сигнала.\n",
          "| узел | ряд | " + " | ".join(str(y) for y in es.YEARS) + " |", "|---|---|" + "---|" * len(es.YEARS)]
    for tf in sorted({nd["tf"] for nd in nodes}):
        nds = [nd for nd in nodes if nd["tf"] == tf]
        packs = [es.build_pair(Path(a.data), p, tf, {nd["det"] for nd in nds}) for p in es.PAIRS36]
        for nd in nds:
            base = es.parse_node(es.node_id(nd["det"], nd["tf"], nd["sd"], nd["ex"], nd["st"], nd["tp"], nd["bh"], "off", nd["lim"]))
            for lab, n_ in (("узел", nd), ("база f=off", base)):
                t = trades_atr(packs, n_)
                cells = []
                for y in es.YEARS:
                    g = t[t["year"] == y]
                    cells.append(f"{g['pnl'].mean():+.2f} · {g['r_atr'].mean():+.3f} · {100 * g['atr_pct'].median():.2f} %" if len(g) else "—")
                md.append(f"| `{nd['det']} {nd['tf']} {nd['sd']} {nd['ex']}:{nd['st']}:{nd['tp']} f={nd['f']}` | {lab} | " + " | ".join(cells) + " |")
    txt = "\n".join(md)
    Path(a.out, "diag_atr.md").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
