"""
Grid 1h / 4h, часть 2 (бриф `agent/factory/briefs/Grid_1h4h_P2_2026-10.md` §3): отчёт по прогонам стенда-цепочкам 2022–2026 (`--years 2022-2026`) на 36 парах —
метрики узла по подмножествам 36 / 10 / 26 (по образцу `gh_report.py`) + эквити с открытыми ногами (DD эквити, K2′ — функции `gp_concur`).

Метрики: PF 2022–2025, ср / мин, гейт M (PF ≥ 1.2 ∀ год и ≥ 1.5 в 3 из 4), класс A (PF ≥ 1.2 ∀ год), USDT/год (Σ IS / 4), N/год, DD закрытых (дневной), DD эквити (часовой),
пик маржи, K2 / K2′ и доход на них, доля стопов, 2026 Σ / PF (входы по 13.10). Ось: «лет из 4, где PF выше опоры» на 10 и на 26 (правило §3: ≥ 3 на обоих), опора — узел --ref
(по умолчанию узел 0 первого прогона).
    python analytics/runs/grid_range/gp_report.py --runs p_3a p_3b=nodes_tag --ref p_3a:0 --out out/p_3/report --title "..."
  run = <тег out>[=<тег файла узлов>] (подписи — nodes_<тег>_tags.json).
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range.gp_concur import H_IS1, YS, dd_level, equity, fnum, load_series  # noqa: E402
from analytics.runs.grid_range.gt_report import COST_PER_LEG, margin_peak, max_dd, pf  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
P10: List[str] = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
P26: List[str] = ("XMR BNB ATOM BCH DOT XLM BTC ADA QTUM LINK IOTA POL DASH HBAR FIL 1000SHIB SOL "
                  "ARPA TAO BAND SUSHI ENJ OP SUI AVAX UNI").split()
SUB: Dict[str, List[str]] = {"36": P10 + P26, "10": P10, "26": P26}
YEARS = [2022, 2023, 2024, 2025]


def metrics(t: pd.DataFrame, eq_on: bool = True) -> Dict:
    ti = t[t["year"].isin(YEARS)]
    r: Dict = {}
    for y in YEARS:
        r[f"PF{y}"] = pf(ti.loc[ti["year"] == y, "pnl"])
    pfs = [r[f"PF{y}"] for y in YEARS]
    fin = [p for p in pfs if np.isfinite(p)]
    r["PFmin"] = float(min(pfs)) if pfs else float("nan")
    r["PFavg"] = float(np.mean(fin)) if fin else float("nan")
    r["gateM"] = bool(all(p >= 1.2 for p in pfs) and sum(p >= 1.5 for p in pfs) >= 3)
    r["classA"] = bool(all(p >= 1.2 for p in pfs))
    r["usd_y"] = float(ti["pnl"].sum()) / 4
    r["N_y"] = len(ti) / 4
    r["DD"] = max_dd(ti["close"], ti["pnl"]) if len(ti) else 0.0
    r["mrg"] = margin_peak(t) if len(t) else 0.0
    r["K2"] = r["mrg"] + 2 * r["DD"]
    r["ret_K2"] = 100 * r["usd_y"] / r["K2"] if r["K2"] > 0 else float("nan")
    if eq_on and len(t):
        eq = equity(t)
        r["DDe"] = dd_level(eq[:H_IS1])
        r["K2e"] = r["mrg"] + 2 * r["DDe"]
        r["ret_K2e"] = 100 * r["usd_y"] / r["K2e"] if r["K2e"] > 0 else float("nan")
        s26 = YS[2026]
        r["DDe2026"] = dd_level(eq[s26], base=float(eq[s26.start - 1]))
    else:
        r["DDe"] = r["K2e"] = r["ret_K2e"] = r["DDe2026"] = float("nan")
    r["stop"] = 100 * float((ti["reason"] == "stop").mean()) if len(ti) else float("nan")
    if "entries" in ti.columns and len(ti):                                     # ход против издержек: издержки ног / валовая прибыль (как gt_report)
        cost = float(ti["entries"].sum()) * COST_PER_LEG
        r["cost_share"] = 100 * cost / (float(ti["pnl"].sum()) + cost) if (float(ti["pnl"].sum()) + cost) > 0 else float("nan")
    else:
        r["cost_share"] = float("nan")
    t6 = t[t["year"] == 2026]
    r["S2026"] = float(t6["pnl"].sum())
    r["PF2026"] = pf(t6["pnl"])
    r["N2026"] = len(t6)
    return r


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--ref", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--no-eq-sub", action="store_true", help="эквити только на 36 парах (быстрее)")
    a = ap.parse_args()
    nodes: List[Dict] = []
    for spec in a.runs:
        tag, ntag = (spec.split("=", 1) + [None])[:2] if "=" in spec else (spec, spec)
        tp = os.path.join(BASE, f"nodes_{ntag}_tags.json")
        tags = json.load(open(tp)) if os.path.exists(tp) else []
        nn = len(pd.read_csv(os.path.join(BASE, "out", tag, "nodes.csv")))
        for k in range(nn):
            nodes.append({"run": tag, "node": k, "label": tags[k] if k < len(tags) else f"{tag}#{k}"})
    ref_run, ref_node = (a.ref.split(":") if a.ref else (nodes[0]["run"], "0"))
    rows = []
    T: Dict = {}
    for nd in nodes:
        _, t = load_series(f"x=stand:{nd['run']}:{nd['node']}")
        T[(nd["run"], nd["node"])] = t
    tr_ref = T[(ref_run, int(ref_node))]
    for nd in nodes:
        t = T[(nd["run"], nd["node"])]
        row = {"run": nd["run"], "node": nd["node"], "label": nd["label"]}
        for s, pl in SUB.items():
            m = metrics(t[t["pair"].isin(pl)], eq_on=(s == "36" or not a.no_eq_sub))
            row.update({f"{k}_{s}": v for k, v in m.items()})
            if s in ("10", "26"):
                rr = tr_ref[tr_ref["pair"].isin(pl)]
                rr = rr[rr["year"].isin(YEARS)]
                ti = t[t["pair"].isin(pl) & t["year"].isin(YEARS)]
                row[f"axis_{s}"] = int(sum(pf(ti.loc[ti["year"] == y, "pnl"]) > pf(rr.loc[rr["year"] == y, "pnl"]) for y in YEARS))
        rows.append(row)
    R = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    R.to_csv(os.path.join(BASE, a.out + ".csv"), index=False)
    L = [f"# {a.title or a.out}", "", f"Опора оси — {ref_run}:{ref_node}. Стенд slip 0.02 %, стейк 100 × 3; IS 2022–2025, 2026 — входы по 13.10 (цепочка одним прогоном).", "",
         "| узел | PF 36: 22 / 23 / 24 / 25 | ср / мин | гейт 36 | класс A 10 / 26 | ось 10 / 26 | USDT/год | N/год | DD | DD экв. | пик маржи | на K2 | на K2′ | стопы % | издержки % вал. | 2026 Σ / PF / DD экв. |",
         "|---|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|"]
    for r in rows:
        L.append(f"| {r['run']}#{r['node']} {r['label']} | {fnum(r['PF2022_36'])} / {fnum(r['PF2023_36'])} / {fnum(r['PF2024_36'])} / {fnum(r['PF2025_36'])} | "
                 f"{fnum(r['PFavg_36'])} / {fnum(r['PFmin_36'])} | {'✓' if r['gateM_36'] else ('A' if r['classA_36'] else '✗')} | "
                 f"{'✓' if r['classA_10'] else '✗'} / {'✓' if r['classA_26'] else '✗'} | {r.get('axis_10', '—')} / {r.get('axis_26', '—')} | {r['usd_y_36']:+.0f} | "
                 f"{r['N_y_36']:.0f} | {r['DD_36']:.0f} | {fnum(r['DDe_36'], 0)} | {r['mrg_36']:.0f} | {fnum(r['ret_K2_36'], 1)} % | {fnum(r['ret_K2e_36'], 1)} % | "
                 f"{fnum(r['stop_36'], 1)} | {fnum(r['cost_share_36'], 0)} | {r['S2026_36']:+.0f} / {fnum(r['PF2026_36'])} / {fnum(r['DDe2026_36'], 0)} |")
    L += ["", "**Подмножества 10 / 26 (PF 22 / 23 / 24 / 25 · USDT/год · DD · на K2′):**", "", "| узел | 10 | 26 |", "|---|---|---|"]
    for r in rows:
        c = []
        for s in ("10", "26"):
            c.append(f"{fnum(r[f'PF2022_{s}'])} / {fnum(r[f'PF2023_{s}'])} / {fnum(r[f'PF2024_{s}'])} / {fnum(r[f'PF2025_{s}'])} · {r[f'usd_y_{s}']:+.0f} · "
                     f"{r[f'DD_{s}']:.0f} · {fnum(r[f'ret_K2e_{s}'], 1)} %")
        L.append(f"| {r['run']}#{r['node']} | " + " | ".join(c) + " |")
    with open(os.path.join(BASE, a.out + ".md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"готово: {a.out}.md ({len(rows)} узлов)")


if __name__ == "__main__":
    main()
