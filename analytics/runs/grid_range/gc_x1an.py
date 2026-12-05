"""
Grid 1h / 4h, часть 5, блок X1 (бриф §2.6): разбор оси «вето входа при флэте» по отчётам `gs_report.py` (out/c_9/report_c_9<x>.csv) и сделкам опор (out/c_9<x>/trades.feather).
Для каждой опоры: сетка q × W по источникам MAJ / BTC / OWN — ось по правилу части 4 (PF выше опоры в ≥ 3 годах из 4 на 10 и на 26, ИЛИ PF мин выше при Σ не ниже −5 %), PF ср / мин,
USDT/год, K2′, доля вето; плато в опорной точке (W 50, q 0.3): соседи (24, 0.3), (100, 0.3), (50, 0.2), (50, 0.4) — ≥ 3 из 4 проходят ось; знак MAJ и BTC (Δ PF мин, Δ USDT/год);
MAJ против собственной волатильности пары (OWN) в той же точке; стороны — Δ по лонгу и шорту. Контроль (г): сделки опоры с флагом MAJ (σ 50 ч, ранг ≤ 0.3 на сигнальном баре —
колонка xr_MAJ50) против без флага внутри терцилей ширины области va_w и ранга ATR % vol_rank (IS 2022–2025): N, Σ, PF.
    bash runs/grid_1h4h_p5/run_py.sh analytics/runs/grid_range/gc_x1an.py --tags c_9a c_9b c_9c c_9d c_9e c_9f c_9g --out out/c_9/x1
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
WS = (24, 50, 100)
QS = (0.2, 0.3, 0.4, 0.5)
YEARS = (2022, 2023, 2024, 2025)


def pf(x: np.ndarray) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else float("inf")


def axis_ok(r: pd.Series, b: pd.Series) -> bool:
    by_axis = int(r["axis_10"]) >= 3 and int(r["axis_26"]) >= 3
    by_min = r["PFmin_36"] > b["PFmin_36"] and r["usd_y_36"] >= 0.95 * b["usd_y_36"]
    return bool(by_axis or by_min)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tags", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    md: List[str] = ["# X1 — вето входа при флэте мажоров: ось, плато q × W, источник, собственная волатильность, контроль (г)", "",
                     "Ось — правило части 4 (PF выше опоры в ≥ 3 / 4 лет на 10 и на 26 **или** PF мин выше при USDT/год ≥ 95 % опоры). Ячейка: ✓/✗ · PF ср / мин · USDT/год · K2′ · доля вето "
                     "(1 − N / N опоры). Опорная точка W 50, q 0.3; плато — ≥ 3 из 4 соседей (24 / 100 ч при 0.3; 0.2 / 0.4 при 50 ч).", ""]
    rows: List[Dict] = []
    for tag in a.tags:
        R = pd.read_csv(os.path.join(BASE, "out", "c_9", f"report_{tag}.csv"))
        nodes = json.load(open(os.path.join(BASE, f"nodes_{tag}.json")))
        tags = json.load(open(os.path.join(BASE, f"nodes_{tag}_tags.json")))
        B = {s: R[(R["node"] == 0) & (R["side"] == s)].iloc[0] for s in ("both", "long", "short")}
        lab = tags[0].replace(" · опора", "")
        md += [f"## {lab} (`{tag}`): опора PF {' / '.join(f'{B['both'][f'PF{y}_36']:.2f}' for y in YEARS)} · ср / мин {B['both']['PFavg_36']:.2f} / {B['both']['PFmin_36']:.2f} · "
               f"+{B['both']['usd_y_36']:.0f} USDT/год · N {B['both']['N_y_36']:.0f}/год · K2′ {B['both']['ret_K2e_36']:.1f} % · 2026 {B['both']['S2026_36']:+.0f}", ""]
        cell: Dict = {}
        for k, nd in enumerate(nodes):
            if not nd.get("xflat"):
                continue
            src, w, q = nd["xflat"].split("|")
            r = {s: R[(R["node"] == k) & (R["side"] == s)].iloc[0] for s in ("both", "long", "short")}
            ok = axis_ok(r["both"], B["both"])
            veto = 1 - r["both"]["N_y_36"] / B["both"]["N_y_36"]
            cell[(src, int(w), float(q))] = (ok, r, veto)
            rows.append({"tag": tag, "opora": lab, "src": src, "W": int(w), "q": float(q), "axis": ok, "veto": veto,
                         **{f"{s}_{m}": r[s][f"{m}_36"] for s in ("both", "long", "short") for m in ("PFavg", "PFmin", "usd_y", "ret_K2e", "S2026")},
                         "axis_10": int(r["both"]["axis_10"]), "axis_26": int(r["both"]["axis_26"]),
                         **{f"PF{y}": r["both"][f"PF{y}_36"] for y in YEARS}})
        for src in ("MAJ", "BTC", "OWN"):
            md += [f"**{src}**", "", "| W \\ q | " + " | ".join(str(q) for q in QS) + " |", "|---|" + "---|" * len(QS)]
            for w in WS:
                cs = []
                for q in QS:
                    ok, r, veto = cell[(src, w, q)]
                    b = r["both"]
                    cs.append(f"{'✓' if ok else '✗'} {b['PFavg_36']:.2f} / {b['PFmin_36']:.2f} · {b['usd_y_36']:+.0f} · {b['ret_K2e_36']:.1f} % · {100 * veto:.0f} %")
                md.append(f"| {w} ч | " + " | ".join(cs) + " |")
            nb = [(24, 0.3), (100, 0.3), (50, 0.2), (50, 0.4)]
            n_ok = sum(cell[(src, w, q)][0] for w, q in nb)
            c_ok = cell[(src, 50, 0.3)][0]
            md += ["", f"Опорная точка {'✓' if c_ok else '✗'}; соседей прошло {n_ok} / 4 → плато {'✓' if c_ok and n_ok >= 3 else '✗'}", ""]
        e = cell[("ETH", 50, 0.3)]
        md.append(f"ETH (50, 0.3): {'✓' if e[0] else '✗'} {e[1]['both']['PFavg_36']:.2f} / {e[1]['both']['PFmin_36']:.2f} · {e[1]['both']['usd_y_36']:+.0f} · {e[1]['both']['ret_K2e_36']:.1f} %")
        m, bt, ow = cell[("MAJ", 50, 0.3)][1], cell[("BTC", 50, 0.3)][1], cell[("OWN", 50, 0.3)][1]
        sgn = lambda r_, s: (r_[s]["PFmin_36"] - B[s]["PFmin_36"], r_[s]["usd_y_36"] - B[s]["usd_y_36"])
        md.append(f"Знак в опорной точке (Δ PF мин · Δ USDT/год): MAJ {sgn(m, 'both')[0]:+.2f} · {sgn(m, 'both')[1]:+.0f}; BTC {sgn(bt, 'both')[0]:+.2f} · {sgn(bt, 'both')[1]:+.0f}; "
                  f"OWN {sgn(ow, 'both')[0]:+.2f} · {sgn(ow, 'both')[1]:+.0f}. По сторонам MAJ: лонг {sgn(m, 'long')[0]:+.2f} · {sgn(m, 'long')[1]:+.0f}, "
                  f"шорт {sgn(m, 'short')[0]:+.2f} · {sgn(m, 'short')[1]:+.0f}. MAJ лучше OWN: PF мин {'да' if m['both']['PFmin_36'] > ow['both']['PFmin_36'] else 'нет'}, "
                  f"K2′ {'да' if m['both']['ret_K2e_36'] > ow['both']['ret_K2e_36'] else 'нет'}")
        # контроль (г): флаг MAJ внутри терцилей ширины области и ранга ATR %
        tp = os.path.join(BASE, "out", tag, "trades.feather")
        if os.path.exists(tp):
            t = pd.read_feather(tp)
            t = t[(t["node"] == 0) & t["year"].isin(YEARS)].copy()
            if "xr_MAJ50" in t.columns:
                t["flag"] = t["xr_MAJ50"] <= 0.3
                md += ["", "Контроль (г) — сделки опоры при флаге MAJ (50 ч, ≤ 0.3) / без флага внутри терцилей (IS): N · Σ · PF", "",
                       "| признак | терциль | с флагом | без флага |", "|---|---|---|---|"]
                for col in ("va_w", "vol_rank"):
                    x = t[col]
                    qs = x.quantile([1 / 3, 2 / 3]).values
                    for i, (lo, hi) in enumerate(((-np.inf, qs[0]), (qs[0], qs[1]), (qs[1], np.inf))):
                        g = t[(x > lo) & (x <= hi)]
                        f, nf = g[g["flag"]], g[~g["flag"]]
                        md.append(f"| {col} | {i + 1} ({lo:.2f}…{hi:.2f}) | {len(f)} · {f['pnl'].sum():+.0f} · {pf(f['pnl'].values):.2f} | {len(nf)} · {nf['pnl'].sum():+.0f} · {pf(nf['pnl'].values):.2f} |")
                fa, na = t[t["flag"]], t[~t["flag"]]
                md.append(f"| всего | — | {len(fa)} · {fa['pnl'].sum():+.0f} · {pf(fa['pnl'].values):.2f} | {len(na)} · {na['pnl'].sum():+.0f} · {pf(na['pnl'].values):.2f} |")
        md.append("")
    pd.DataFrame(rows).to_csv(os.path.join(BASE, a.out + ".csv"), index=False)
    open(os.path.join(BASE, a.out + ".md"), "w").write("\n".join(md) + "\n")
    print(f"готово → {a.out}.md", flush=True)


if __name__ == "__main__":
    main()
