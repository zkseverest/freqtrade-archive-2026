#!/usr/bin/env python3
"""
x3: разбор «узел хуже p50 плацебо» (бриф §3 x3, правило «хуже p50 → разбор стенда»): помесячно для годов, где средний PnL сделки
узла ниже p50 всех плацебо (2022, 2026), — N / Σ / средний PnL узла и того же носителя без фильтра (тот же выход, f = off),
доля сделок узла в месяцах с наибольшим убытком базы. Ответ: объясняется ли провал составом месяцев (обвалы) или стенд считает
сделки узла иначе, чем сделки базы (тогда средний на сделку узла внутри одного месяца систематически хуже базы).

Запуск: python3 analytics/runs/extrema/x3_diag_months.py --data <dir> --nodes analytics/runs/extrema/nodes_x3.txt --out runs/extrema/stand/x3
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.extrema import extrema_stand as es  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--nodes", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--years", default="2022,2026")
    a = ap.parse_args()
    nodes = [es.parse_node(x) for x in es.read_nodes("@" + a.nodes)]
    nodes = [nd for nd in nodes if nd["sd"] == "L"]
    years = [int(y) for y in a.years.split(",")]
    md = ["# x3: разбор «хуже p50 плацебо» — помесячно, узел против того же носителя без фильтра (тот же выход)\n",
          "Ячейка: N · Σ USDT · средний на сделку. «Δ ср.» — средний узла минус средний базы в том же месяце.\n"]
    for tf in sorted({nd["tf"] for nd in nodes}):
        nds = [nd for nd in nodes if nd["tf"] == tf]
        packs = [es.build_pair(Path(a.data), p, tf, {nd["det"] for nd in nds}) for p in es.PAIRS36]
        for nd in nds:
            base = es.parse_node(es.node_id(nd["det"], nd["tf"], nd["sd"], nd["ex"], nd["st"], nd["tp"], nd["bh"], "off", nd["lim"]))
            _, tn = es.run_node(packs, nd, keep_trades=True)
            _, tb = es.run_node(packs, base, keep_trades=True)
            md.append(f"## `{nd['id']}`\n")
            md.append("| месяц | узел N · Σ · ср. | база N · Σ · ср. | Δ ср. |")
            md.append("|---|---|---|---|")
            for t in (tn, tb):
                t["m"] = pd.to_datetime(t["entry_time"], utc=True).dt.strftime("%Y-%m")
            worse = 0
            tot = 0
            for y in years:
                for m in sorted(set(tn.loc[tn["year"] == y, "m"]) | set(tb.loc[tb["year"] == y, "m"])):
                    xn, xb = tn[tn["m"] == m]["pnl"], tb[tb["m"] == m]["pnl"]
                    dn = xn.mean() - xb.mean() if len(xn) and len(xb) else float("nan")
                    if len(xn) >= 5 and len(xb) >= 5:
                        tot += 1
                        worse += int(dn < 0)
                    md.append(f"| {m} | {len(xn)} · {xn.sum():+.0f} · {xn.mean() if len(xn) else float('nan'):+.2f} | "
                              f"{len(xb)} · {xb.sum():+.0f} · {xb.mean() if len(xb) else float('nan'):+.2f} | {dn:+.2f} |")
            md.append(f"\nМесяцев (N ≥ 5 у обоих), где средний узла хуже базы: {worse} из {tot}.\n")
    txt = "\n".join(md)
    Path(a.out, "diag_months.md").write_text(txt, encoding="utf-8")
    print(txt[:200])


if __name__ == "__main__":
    main()
