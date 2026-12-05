"""
Grid-Range m5 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §13.4, блок B): ETH/BTC — носители без ML (К6, К6_8, GW8 = GN8; справочно К1 / К3) на споте
(IS 2022–2025 + 2026) и перпе (2024-05 → 2026-09); место ETH/BTC среди 36 пар того же носителя (Σ/год и мин. PF IS); Δ спот ↔ перп на общем окне.

    bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m5_b_table.py
Источники: out/m5_B_spot, out/m5_B_perp, out/m5_B_36 (trades.feather), метки out/m5/m5_B_nodes_tags.json.
"""
from __future__ import annotations

import json
import os
from typing import List

import numpy as np
import pandas as pd

OUT = "/home/dev/trade/analytics/runs/grid_range/out"
IS_YEARS = (2022, 2023, 2024, 2025)
COMMON0 = pd.Timestamp("2024-05-01", tz="UTC")


def pf(x: pd.Series) -> float:
    g, l_ = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return g / l_ if l_ > 0 else (float("inf") if g > 0 else float("nan"))


def load(tag: str) -> pd.DataFrame:
    p = os.path.join(OUT, tag, "trades.feather")
    if not os.path.exists(p):
        return pd.DataFrame()
    t = pd.read_feather(p)
    t["open"] = pd.to_datetime(t["open"], utc=True)
    return t


def dd_of(t: pd.DataFrame) -> float:
    if t.empty:
        return 0.0
    c = t.groupby((t["open"] + pd.to_timedelta(t["dur_h"], unit="h")).dt.floor("D"))["pnl"].sum().sort_index().cumsum()
    return float((c.cummax().clip(lower=0) - c).max())


def fmt(x: float, nd: int = 2) -> str:
    return "∞" if np.isinf(x) else ("—" if np.isnan(x) else f"{x:.{nd}f}")


def main() -> None:
    tags = json.load(open(os.path.join(OUT, "m5", "m5_B_nodes_tags.json")))
    sp, pe, p36 = load("m5_B_spot"), load("m5_B_perp"), load("m5_B_36")
    L: List[str] = ["# Grid m5 §13.4 — ETH/BTC (только правила, без ML и без пин-бара у К6 / К6_8 / GW8; К1 / К3 — справочно, с пин-баром; стенд slip 0.02 %, стейк 100 × 3 условных единиц)", "",
                    "| носитель | рынок | год | N | PF | Σ | maxDD |", "|---|---|---|---:|---:|---:|---:|"]
    rank_rows = []
    for k, tg in enumerate(tags):
        c = tg.split("|")[0]
        for name, t, years in (("спот", sp, list(IS_YEARS) + [2026]), ("перп", pe, [2024, 2025, 2026])):
            tk = t[t["node"] == k] if not t.empty else t
            for y in years:
                ty = tk[tk["year"] == y] if not tk.empty else tk
                L.append(f"| {c} | {name} | {y} | {len(ty)} | {fmt(pf(ty['pnl'])) if len(ty) else '—'} | {ty['pnl'].sum() if len(ty) else 0:+.0f} | {dd_of(ty):.0f} |")
            if not tk.empty:
                ti = tk[tk["year"].isin(IS_YEARS)] if name == "спот" else tk
                L.append(f"| {c} | {name} | всё окно | {len(ti)} | {fmt(pf(ti['pnl']))} | {ti['pnl'].sum():+.0f} | {dd_of(ti):.0f} |")
        # место среди 36 пар (IS 2022–2025): Σ/год и мин. PF по годам
        if not p36.empty and not sp.empty:
            t36 = p36[(p36["node"] == k) & p36["year"].isin(IS_YEARS)]
            per = []
            for pr, g in t36.groupby("pair"):
                yrs = sorted(g["year"].unique())
                pfs = [pf(g.loc[g["year"] == y, "pnl"]) for y in IS_YEARS if y in yrs]
                per.append((pr, g["pnl"].sum() / max(1, len(yrs)), min(pfs) if pfs else np.nan))
            te = sp[(sp["node"] == k) & sp["year"].isin(IS_YEARS)]
            pfs_e = [pf(te.loc[te["year"] == y, "pnl"]) for y in IS_YEARS if (te["year"] == y).any()]
            s_e, m_e = te["pnl"].sum() / 4, (min(pfs_e) if pfs_e else np.nan)
            sy = sorted([x[1] for x in per], reverse=True)
            mp = sorted([x[2] for x in per if np.isfinite(x[2])], reverse=True)
            rank_rows.append(f"| {c} | {s_e:+.0f} | {1 + sum(v > s_e for v in sy)} из {len(sy) + 1} (медиана 36 пар {np.median(sy):+.0f}) | "
                             f"{fmt(m_e)} | {1 + sum(v > m_e for v in mp) if np.isfinite(m_e) else '—'} из {len(mp) + 1} (медиана {np.median(mp):.2f}) |")
    L += ["", "## Место ETH/BTC (спот) среди 36 пар того же носителя (IS 2022–2025)", "",
          "| носитель | Σ/год ETH/BTC | место по Σ/год | мин. PF ETH/BTC | место по мин. PF |", "|---|---:|---|---:|---|"] + rank_rows
    # Δ спот ↔ перп на общем окне
    L += ["", f"## Спот ↔ перп на общем окне (вход с {COMMON0:%Y-%m-%d})", "", "| носитель | N спот / перп (ΔN) | Σ спот / перп (ΔΣ) | совпало входов (пара бар сторона) |",
          "|---|---|---|---:|"]
    for k, tg in enumerate(tags):
        if sp.empty or pe.empty:
            break
        a = sp[(sp["node"] == k) & (sp["open"] >= COMMON0)]
        b = pe[(pe["node"] == k) & (pe["open"] >= COMMON0)]
        same = len(set(zip(a["open"], a["side"])) & set(zip(b["open"], b["side"])))
        dn = (len(b) - len(a)) / len(a) * 100 if len(a) else float("nan")
        ds = (b["pnl"].sum() - a["pnl"].sum()) / abs(a["pnl"].sum()) * 100 if a["pnl"].sum() else float("nan")
        L.append(f"| {tg.split('|')[0]} | {len(a)} / {len(b)} ({fmt(dn, 1)} %) | {a['pnl'].sum():+.0f} / {b['pnl'].sum():+.0f} ({fmt(ds, 1)} %) | {same} |")
    md = "\n".join(L)
    os.makedirs(os.path.join(OUT, "m5"), exist_ok=True)
    open(os.path.join(OUT, "m5", "m5_B_table.md"), "w").write(md + "\n")
    print(md)
    print("M5_B_OK")


if __name__ == "__main__":
    main()
