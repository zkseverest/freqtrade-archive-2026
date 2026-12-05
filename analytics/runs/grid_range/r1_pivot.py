"""
Grid-Range R1: сводка «триггер × режим» по summary.csv / nodes.csv стенда: в ячейке — PF мин по годам / число лет с PF ≥ 1.0 / Σ USDT (тыс.) / N.
Лучшие узлы (мин. PF по годам) и сравнение каждого режима с «off» того же триггера (на скольких годах PF выше).

    python3 r1_pivot.py --dir analytics/runs/grid_range/out/R1 [--years 2022 2023 2024 2025] [--out .../R1/pivot.md]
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
    ap.add_argument("--min-n", type=int, default=100, help="минимум сделок за всё окно для участия в топе")
    a = ap.parse_args()
    s = pd.read_csv(os.path.join(a.dir, "summary.csv"))
    nd = pd.read_csv(os.path.join(a.dir, "nodes.csv"))
    s = s[s["side"] == "both"]
    rows = []
    for k, n in nd.iterrows():
        sk = s[s["node"] == n["node"]]
        pfs = []
        for y in a.years:
            v = sk[sk["year"].astype(str) == str(y)]["PF"]
            pfs.append(float(v.iloc[0]) if len(v) and pd.notna(v.iloc[0]) else np.nan)
        al = sk[sk["year"] == "all"]
        tot = float(al["sum"].iloc[0]) if len(al) and pd.notna(al["sum"].iloc[0]) else 0.0
        N = int(al["N"].iloc[0]) if len(al) else 0
        dd = float(al["maxDD"].iloc[0]) if len(al) and pd.notna(al["maxDD"].iloc[0]) else np.nan
        rows.append({"node": int(n["node"]), "trigger": n.get("trigger"), "regime": n.get("regime"), "mean": n.get("mean_mode"),
                     "pf": pfs, "pf_min": np.nanmin(pfs) if not all(np.isnan(pfs)) else np.nan, "pf_mean": np.nanmean(pfs) if not all(np.isnan(pfs)) else np.nan,
                     "years_ge1": int(sum(1 for v in pfs if v >= 1.0)), "sum": tot, "N": N, "dd": dd})
    df = pd.DataFrame(rows)
    trigs = list(dict.fromkeys(df["trigger"]))
    regs = list(dict.fromkeys(df["regime"]))
    lines = [f"# R1 · триггер × режим · {a.dir}", "", "Ячейка: PF мин по годам / лет с PF ≥ 1 из 4 / Σ тыс. USDT / N сделок (36 пар, 2022–2025, стейк 100 × 3).", "",
             "| триггер \\ режим | " + " | ".join(regs) + " |", "|---|" + "---|" * len(regs)]
    for t in trigs:
        cells = []
        for r in regs:
            x = df[(df["trigger"] == t) & (df["regime"] == r)]
            if x.empty or x["N"].iloc[0] == 0:
                cells.append("—")
            else:
                x = x.iloc[0]
                cells.append(f"{x['pf_min']:.2f} / {x['years_ge1']} / {x['sum'] / 1000:+.1f} / {x['N']}")
        lines.append(f"| {t} | " + " | ".join(cells) + " |")
    # топ по мин. PF
    top = df[df["N"] >= a.min_n].sort_values(["years_ge1", "pf_min"], ascending=False).head(15)
    lines += ["", f"## Топ-15 по (лет с PF ≥ 1, мин. PF), N ≥ {a.min_n}", "", "| узел | триггер | режим | средняя | PF 2022 / 23 / 24 / 25 | мин | Σ | N | maxDD |", "|---|---|---|---|---|---:|---:|---:|---:|"]
    for _, x in top.iterrows():
        lines.append(f"| {x['node']} | {x['trigger']} | {x['regime']} | {x['mean']} | {' / '.join(f'{v:.2f}' for v in x['pf'])} | {x['pf_min']:.2f} | {x['sum']:.0f} | {x['N']} | {x['dd']:.0f} |")
    # режим против off по каждому триггеру: на скольких годах PF выше
    lines += ["", "## Режим против «off» (тот же триггер): число лет из 4, где PF режима выше; в скобках ΔΣ тыс.", "",
              "| триггер | " + " | ".join(r for r in regs if r != "off") + " |", "|---|" + "---|" * (len(regs) - 1)]
    for t in trigs:
        base = df[(df["trigger"] == t) & (df["regime"] == "off")]
        if base.empty:
            continue
        bpf = base.iloc[0]["pf"]
        cells = []
        for r in regs:
            if r == "off":
                continue
            x = df[(df["trigger"] == t) & (df["regime"] == r)]
            if x.empty or x["N"].iloc[0] == 0:
                cells.append("—")
                continue
            x = x.iloc[0]
            better = sum(1 for p, b in zip(x["pf"], bpf) if not np.isnan(p) and not np.isnan(b) and p > b)
            cells.append(f"{better} ({(x['sum'] - base.iloc[0]['sum']) / 1000:+.1f})")
        lines.append(f"| {t} | " + " | ".join(cells) + " |")
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
