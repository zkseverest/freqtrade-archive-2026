"""
Grid-Range R2: сводка «носитель (триггер:режим:стоп) × выход при старте тренда» по summary.csv / nodes.csv стенда.
Ячейка: PF мин по годам / лет с PF ≥ 1 / Σ тыс. USDT / N; второй блок — детектор против «off» того же носителя (лет из 4, где PF выше; ΔΣ тыс.).

    python3 r2_pivot.py --dir analytics/runs/grid_range/out/R2 [--out .../R2/pivot.md]
"""
from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--years", nargs="*", type=int, default=[2022, 2023, 2024, 2025])
    ap.add_argument("--out", default=None)
    ap.add_argument("--top", type=int, default=20)
    a = ap.parse_args()
    s = pd.read_csv(os.path.join(a.dir, "summary.csv"))
    nd = pd.read_csv(os.path.join(a.dir, "nodes.csv"))
    s = s[s["side"] == "both"]
    rows = []
    for _, n in nd.iterrows():
        sk = s[s["node"] == n["node"]]
        pfs = []
        for y in a.years:
            v = sk[sk["year"].astype(str) == str(y)]["PF"]
            pfs.append(float(v.iloc[0]) if len(v) and pd.notna(v.iloc[0]) else np.nan)
        al = sk[sk["year"] == "all"]
        tot = float(al["sum"].iloc[0]) if len(al) and pd.notna(al["sum"].iloc[0]) else 0.0
        N = int(al["N"].iloc[0]) if len(al) else 0
        dd = float(al["maxDD"].iloc[0]) if len(al) and pd.notna(al["maxDD"].iloc[0]) else np.nan
        stop_share = float(al["stop_share"].iloc[0]) if len(al) and "stop_share" in al.columns and pd.notna(al["stop_share"].iloc[0]) else np.nan
        carrier = f"{n.get('trigger')}:{n.get('regime')}:{n.get('sl_mode')}"
        rows.append({"node": int(n["node"]), "carrier": carrier, "exit": str(n.get("regime_exit")), "pf": pfs,
                     "pf_min": np.nanmin(pfs) if not all(np.isnan(pfs)) else np.nan, "years_ge1": int(sum(1 for v in pfs if v >= 1.0)),
                     "sum": tot, "N": N, "dd": dd, "stop": stop_share})
    df = pd.DataFrame(rows)
    carriers = list(dict.fromkeys(df["carrier"]))
    exits = list(dict.fromkeys(df["exit"]))
    lines = [f"# R2 · носитель × выход при старте тренда · {a.dir}", "", "Ячейка: PF мин / лет с PF ≥ 1 / Σ тыс. / N.", "",
             "| носитель (триггер:режим:стоп) | " + " | ".join(exits) + " |", "|---|" + "---|" * len(exits)]
    for c in carriers:
        cells = []
        for e in exits:
            x = df[(df["carrier"] == c) & (df["exit"] == e)]
            if x.empty or x["N"].iloc[0] == 0:
                cells.append("—")
            else:
                x = x.iloc[0]
                cells.append(f"{x['pf_min']:.2f} / {x['years_ge1']} / {x['sum'] / 1000:+.1f} / {x['N']}")
        lines.append(f"| {c} | " + " | ".join(cells) + " |")
    lines += ["", "## Детектор против «off» того же носителя: лет из 4, где PF выше (ΔΣ тыс.)", "",
              "| носитель | " + " | ".join(e for e in exits if e != "off") + " |", "|---|" + "---|" * (len(exits) - 1)]
    agg = {e: [] for e in exits if e != "off"}
    for c in carriers:
        base = df[(df["carrier"] == c) & (df["exit"] == "off")]
        if base.empty:
            continue
        bpf = base.iloc[0]["pf"]
        cells = []
        for e in exits:
            if e == "off":
                continue
            x = df[(df["carrier"] == c) & (df["exit"] == e)]
            if x.empty or x["N"].iloc[0] == 0:
                cells.append("—")
                continue
            x = x.iloc[0]
            better = sum(1 for p, b in zip(x["pf"], bpf) if not np.isnan(p) and not np.isnan(b) and p > b)
            agg[e].append(better)
            cells.append(f"{better} ({(x['sum'] - base.iloc[0]['sum']) / 1000:+.1f})")
        lines.append(f"| {c} | " + " | ".join(cells) + " |")
    lines.append("| **носителей с ≥ 3 годами лучше** | " + " | ".join(f"{sum(1 for v in agg[e] if v >= 3)} из {len(agg[e])}" for e in exits if e != "off") + " |")
    top = df[df["N"] >= 100].sort_values(["years_ge1", "pf_min"], ascending=False).head(a.top)
    lines += ["", f"## Топ-{a.top} по (лет с PF ≥ 1, мин. PF), N ≥ 100", "", "| узел | носитель | выход | PF 2022 / 23 / 24 / 25 | мин | Σ | N | стоп % | maxDD |", "|---|---|---|---|---:|---:|---:|---:|---:|"]
    for _, x in top.iterrows():
        lines.append(f"| {x['node']} | {x['carrier']} | {x['exit']} | {' / '.join(f'{v:.2f}' for v in x['pf'])} | {x['pf_min']:.2f} | {x['sum']:.0f} | {x['N']} | {x['stop']:.0f} | {x['dd']:.0f} |")
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
