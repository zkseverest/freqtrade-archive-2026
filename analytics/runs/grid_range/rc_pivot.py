"""
Grid-Range RC: сводка подтверждения паттернами. (a) носитель × (confirm, окно) для первого входа; (b) носитель × (докупок, add_cond, тейк) для докупок.
Ячейка: PF мин по годам / лет с PF ≥ 1 / Σ тыс. / N.

    python3 rc_pivot.py --dir analytics/runs/grid_range/out/RC [--out .../RC/pivot.md]
"""
from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd


def load(dir_: str, years):
    s = pd.read_csv(os.path.join(dir_, "summary.csv"))
    nd = pd.read_csv(os.path.join(dir_, "nodes.csv"))
    s = s[s["side"] == "both"]
    rows = []
    for _, n in nd.iterrows():
        sk = s[s["node"] == n["node"]]
        pfs = []
        for y in years:
            v = sk[sk["year"].astype(str) == str(y)]["PF"]
            pfs.append(float(v.iloc[0]) if len(v) and pd.notna(v.iloc[0]) else np.nan)
        al = sk[sk["year"] == "all"]
        tot = float(al["sum"].iloc[0]) if len(al) and pd.notna(al["sum"].iloc[0]) else 0.0
        N = int(al["N"].iloc[0]) if len(al) else 0
        dd = float(al["maxDD"].iloc[0]) if len(al) and pd.notna(al["maxDD"].iloc[0]) else np.nan
        legs = float(al["legs"].iloc[0]) if len(al) and "legs" in al.columns and pd.notna(al["legs"].iloc[0]) else np.nan
        rows.append({"node": int(n["node"]), "carrier": f"{n.get('trigger')}:{n.get('regime')}", "exit": str(n.get("regime_exit")),
                     "confirm": str(n.get("confirm")), "win": int(n.get("confirm_win", 0)), "adds": int(n.get("max_adds", 0)),
                     "cond": str(n.get("add_cond")), "aux": str(n.get("aux_exit")), "sl": str(n.get("sl_mode")),
                     "pf": pfs, "pf_min": np.nanmin(pfs) if not all(np.isnan(pfs)) else np.nan,
                     "years_ge1": int(sum(1 for v in pfs if v >= 1.0)), "sum": tot, "N": N, "dd": dd, "legs": legs})
    return pd.DataFrame(rows)


def cell(x) -> str:
    if x is None or x["N"] == 0:
        return "—"
    return f"{x['pf_min']:.2f} / {x['years_ge1']} / {x['sum'] / 1000:+.1f} / {x['N']}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--years", nargs="*", type=int, default=[2022, 2023, 2024, 2025])
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    df = load(a.dir, a.years)
    lines = [f"# RC · подтверждение паттернами · {a.dir}", "", "Ячейка: PF мин / лет с PF ≥ 1 / Σ тыс. / N.", ""]
    # (a) вход
    da = df[df["adds"] == 0]
    combos = [("off", 0)] + [(c, w) for c in ("pin", "ppr", "ob", "any") for w in (0, 2, 4)]
    lines += ["## (a) Первый вход: носитель (триггер:режим, выход) × подтверждение (паттерн, окно баров)", "",
              "| носитель | " + " | ".join(f"{c}/{w}" for c, w in combos) + " |", "|---|" + "---|" * len(combos)]
    for (car, ex), g in da.groupby(["carrier", "exit"], sort=False):
        cells = []
        for c, w in combos:
            x = g[(g["confirm"] == c) & (g["win"] == w)]
            cells.append(cell(x.iloc[0]) if len(x) else "—")
        lines.append(f"| {car} ({ex}) | " + " | ".join(cells) + " |")
    # (b) докупки
    db = df[df["adds"] > 0]
    combos_b = [(ad, cd, au) for ad in (1, 3) for cd in ("always", "candle", "pin", "ppr", "ob") for au in ("prev", "hold")]
    lines += ["", "## (b) Докупки на уровнях решётки: носитель × (докупок, условие, тейк ноги) — ячейка + ног/сделку", "",
              "| носитель (стоп) | " + " | ".join(f"{ad}/{cd}/{au}" for ad, cd, au in combos_b) + " |", "|---|" + "---|" * len(combos_b)]
    for (car, sl), g in db.groupby(["carrier", "sl"], sort=False):
        cells = []
        for ad, cd, au in combos_b:
            x = g[(g["adds"] == ad) & (g["cond"] == cd) & (g["aux"] == au)]
            cells.append((cell(x.iloc[0]) + f" · {x.iloc[0]['legs']:.2f}") if len(x) else "—")
        lines.append(f"| {car} ({sl}) | " + " | ".join(cells) + " |")
    top = df[df["N"] >= 100].sort_values(["years_ge1", "pf_min"], ascending=False).head(15)
    lines += ["", "## Топ-15 по (лет с PF ≥ 1, мин. PF), N ≥ 100", "", "| узел | носитель | выход | confirm/окно | докупок/условие/тейк | PF 2022 / 23 / 24 / 25 | мин | Σ | N | maxDD |", "|---|---|---|---|---|---|---:|---:|---:|---:|"]
    for _, x in top.iterrows():
        lines.append(f"| {x['node']} | {x['carrier']} | {x['exit']} | {x['confirm']}/{x['win']} | {x['adds']}/{x['cond']}/{x['aux']} | {' / '.join(f'{v:.2f}' for v in x['pf'])} | {x['pf_min']:.2f} | {x['sum']:.0f} | {x['N']} | {x['dd']:.0f} |")
    text = "\n".join(lines)
    print(text)
    if a.out:
        open(a.out, "w").write(text)


if __name__ == "__main__":
    main()
