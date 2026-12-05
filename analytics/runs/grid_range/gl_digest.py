"""
Grid-Range M: выжимка прогона стенда с осью ml (бриф `Grid_Range_ML_2026-10.md` §6, §8) — компактные таблицы для директора.

По каждому узлу (метка «носитель|ml» из <tags>.json): сделок / год (IS), USDT / год портфель и на пару (36), PF по годам IS, PF средний, мин. PF, все годы ≥ 0,
maxDD (IS, по дням закрытия), пик маржи (IS: Σ стейка открытых сделок, стейк сделки = 100 × ног), доход на достаточный капитал (пик маржи + 2·maxDD) %/год,
2026 (Σ, PF), доля сделок от «базы на популяции» (ml base_dp того же носителя); правила: гейт M (PF ≥ 1.2 ∀ год IS и ≥ 1.5 в ≥ 3 из 4),
«против носителя» (на популяции: Σ IS, мин. PF, maxDD, доход на капитал — не хуже в 3 из 4, ни одна хуже > 10 %; доля сделок — информационно, условие N ≥ 50 % снято 14.10).

    bash runs/run_py.sh analytics/runs/grid_range/gl_digest.py --tag m1_A1 --tags analytics/runs/grid_range/nodes_m1_A1_tags.json [--top 8]
Выход: out/<tag>/digest.csv (все узлы), out/<tag>/digest.md (лестница по носителям: база, база на популяции, лучшие по семьям голов, проходы).
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List

import numpy as np
import pandas as pd

OUT_DIR = "/home/dev/trade/analytics/runs/grid_range/out"
IS_YEARS = [2022, 2023, 2024, 2025]
N_PAIRS = 36


def pf(x: pd.Series) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else float("inf")


def max_dd(t: pd.DataFrame) -> float:
    if t.empty:
        return 0.0
    ex = t["open"] + pd.to_timedelta(t["dur_h"], unit="h")
    d = t.groupby(ex.dt.floor("D"))["pnl"].sum().sort_index().cumsum()
    return float((d.cummax().clip(lower=0) - d).max())


def peak_margin(t: pd.DataFrame) -> float:
    if t.empty:
        return 0.0
    st = t["open"].values.astype("datetime64[ns]").astype(np.int64)
    en = (t["open"] + pd.to_timedelta(t["dur_h"], unit="h")).values.astype("datetime64[ns]").astype(np.int64)
    m = 100.0 * t["max_legs"].values.astype(float)
    ev = np.concatenate([np.stack([st, m], 1), np.stack([en, -m], 1)])
    ev = ev[np.lexsort((ev[:, 1], ev[:, 0]))]                  # на одном моменте сначала закрытия (отрицательные)
    return float(np.cumsum(ev[:, 1]).max())


def md_table(df: pd.DataFrame) -> str:
    """Markdown-таблица без tabulate (в образе его может не быть)."""
    cols = list(df.columns)
    lines = ["| " + " | ".join(cols) + " |", "|" + "---|" * len(cols)]
    for _, r in df.iterrows():
        lines.append("| " + " | ".join("" if (isinstance(v, float) and np.isnan(v)) else str(v) for v in r.values) + " |")
    return "\n".join(lines)


def family(ml: str) -> str:
    if ml in ("none", "base_dp"):
        return ml
    spec = ml.split("@")[0]
    atoms = spec.split("+")
    if len(atoms) > 1 or spec.startswith("and_up"):
        return "сочетание"
    kind, head = atoms[0].split(":")[:2]
    if head.startswith(("ref_", "nref_")):
        return "правило"
    return f"{head.split('_')[0]}·{kind}"


def node_row(t: pd.DataFrame) -> Dict:
    ti = t[t["year"].isin(IS_YEARS)]
    r: Dict = {"N_IS": len(ti), "N_yr": round(len(ti) / len(IS_YEARS), 1)}
    pfs = []
    for y in IS_YEARS:
        ty = ti[ti["year"] == y]
        p = pf(ty["pnl"]) if len(ty) else float("nan")
        r[f"PF{y}"] = round(p, 2)
        r[f"S{y}"] = round(float(ty["pnl"].sum()), 0)
        pfs.append(p)
    pfs_a = np.array(pfs, dtype=float)
    r["PFmin"] = round(float(np.nanmin(pfs_a)), 2) if np.isfinite(pfs_a).any() else float("nan")
    r["PFmean"] = round(float(np.nanmean(np.where(np.isinf(pfs_a), np.nan, pfs_a))), 2) if np.isfinite(pfs_a).any() else float("nan")
    r["years_pos"] = int(sum(r[f"S{y}"] >= 0 for y in IS_YEARS))
    r["S_IS"] = round(float(ti["pnl"].sum()), 0)
    r["usd_yr"] = round(r["S_IS"] / len(IS_YEARS), 0)
    r["usd_yr_pair"] = round(r["usd_yr"] / N_PAIRS, 1)
    r["DD"] = round(max_dd(ti), 0)
    r["margin"] = round(peak_margin(ti), 0)
    cap = r["margin"] + 2.0 * r["DD"]
    r["roc"] = round(100.0 * r["usd_yr"] / cap, 1) if cap > 0 else float("nan")
    t26 = t[t["year"] == 2026]
    r["S2026"] = round(float(t26["pnl"].sum()), 0)
    r["PF2026"] = round(pf(t26["pnl"]), 2) if len(t26) else float("nan")
    r["gateM"] = bool(np.isfinite(pfs_a).all() and (pfs_a >= 1.2).all() and (pfs_a >= 1.5).sum() >= 3)
    return r


def vs_base(r: Dict, b: Dict) -> Dict:
    """Правило «против носителя» на популяции: 4 метрики (Σ IS, мин. PF, maxDD ≤, доход на капитал), 3 из 4 не хуже, ни одна хуже > 10 %.
    Доля сделок N_share — информационная колонка: условие «N ≥ 50 %» снято решением пользователя 14.10.2026 (vs_pass_n50 — прежнее правило, для сверки)."""
    def rel(a: float, base: float, higher: bool) -> float:
        if not np.isfinite(a) or not np.isfinite(base) or base == 0:
            return float("nan")
        return (a - base) / abs(base) if higher else (base - a) / abs(base)
    rels = [rel(r["S_IS"], b["S_IS"], True), rel(r["PFmin"], b["PFmin"], True), rel(r["DD"], b["DD"], False), rel(r["roc"], b["roc"], True)]
    ok = sum(1 for x in rels if np.isfinite(x) and x >= 0)
    worst = min((x for x in rels if np.isfinite(x)), default=float("nan"))
    nshare = r["N_IS"] / b["N_IS"] if b["N_IS"] else float("nan")
    passed = bool(ok >= 3 and np.isfinite(worst) and worst >= -0.10)
    return {"vs_ok": ok, "vs_worst": round(worst, 3) if np.isfinite(worst) else float("nan"), "N_share": round(nshare, 2),
            "vs_pass": passed, "vs_pass_n50": bool(passed and nshare >= 0.5)}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--tags", required=True)
    ap.add_argument("--top", type=int, default=6)
    ap.add_argument("--out-dir", default=OUT_DIR)
    a = ap.parse_args()
    d = os.path.join(a.out_dir, a.tag)
    tr = pd.read_feather(os.path.join(d, "trades.feather"))
    tags: List[str] = json.load(open(a.tags))
    rows = []
    for k, tag in enumerate(tags):
        car, _, ml = tag.partition("|")
        t = tr[tr["node"] == k]
        r = {"node": k, "carrier": car, "ml": ml, "family": family(ml)}
        r.update(node_row(t))
        rows.append(r)
    # база «на популяции» — ml base_dp; если её нет в прогоне — none (популяция покрывает все сетапы IS: base_dp = none побайтно, итерация 2)
    base_of = {r["carrier"]: r for r in rows if r["ml"] == "none"}
    base_of.update({r["carrier"]: r for r in rows if r["ml"] == "base_dp"})
    for r in rows:
        b = base_of.get(r["carrier"])
        r.update(vs_base(r, b) if b is not None else {"vs_ok": np.nan, "vs_worst": np.nan, "N_share": np.nan, "vs_pass": False, "vs_pass_n50": False})
    df = pd.DataFrame(rows)
    out = []
    df.to_csv(os.path.join(d, "digest.csv"), index=False)
    cols = ["ml", "N_yr", "PF2022", "PF2023", "PF2024", "PF2025", "PFmin", "PFmean", "years_pos", "usd_yr", "usd_yr_pair", "DD", "margin", "roc",
            "S2026", "PF2026", "N_share", "gateM", "vs_pass"]
    cols = [c for c in cols if c in df.columns]
    for car in df["carrier"].unique():
        dc = df[df["carrier"] == car]
        out.append(f"\n### {car} — узлов {len(dc)}; гейт M проходят {int(dc['gateM'].sum())}, «против носителя» — {int(dc.get('vs_pass', pd.Series(dtype=bool)).fillna(False).sum())}, оба — "
                   f"{int((dc['gateM'] & dc.get('vs_pass', False).fillna(False).astype(bool)).sum()) if 'vs_pass' in dc else 0}\n")
        keep = dc[dc["ml"].isin(["none", "base_dp"])]
        best = []
        for fam, g in dc[~dc["ml"].isin(["none", "base_dp"])].groupby("family"):
            g = g.sort_values(["gateM", "PFmin", "S_IS"], ascending=False)
            best.append(g.head(2))
        if best:
            keep = pd.concat([keep] + best)
        passed = dc[dc["gateM"] & dc.get("vs_pass", False).fillna(False).astype(bool)] if "vs_pass" in dc else dc.iloc[0:0]
        keep = pd.concat([keep, passed.sort_values("PFmin", ascending=False).head(a.top)]).drop_duplicates("node")
        out.append(md_table(keep[cols]))
    md = "\n".join(out)
    open(os.path.join(d, "digest.md"), "w").write(md)
    print(md)


if __name__ == "__main__":
    main()
