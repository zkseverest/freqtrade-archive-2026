"""
Grid 1h, часть 7, блок G (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.3): сводка приёмки ML-узлов по отчёту `gs_report.py` (csv) — таблица «узел × сторона»: PF 22–25,
ср / мин, лет PF выше носителя (та же сторона), USDT/год и Δ к носителю, N/год и доля вето, DD закр. / экв., K2′ (доход на K2′), 2026 Σ / PF, ориентиры (PF ср > 1.25, мин > 0.9);
плацебо ML (если задано: `out/<тег>/placebo_k2e_sum.csv` — K2′ факт / p95 / перцентиль; `placebo_ml.csv` — лет PF выше p95). Только факты — без вердиктов «работает».
    python analytics/runs/grid_range/ge_gsum.py --report out/e_3/report_e_3a.csv --ref e_3a:0 [--placebo e_3a:2=e_3p:0 …] --out out/e_3/sum_e_3a.md --title "…"
"""
from __future__ import annotations

import argparse
import os
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
YRS = (2022, 2023, 2024, 2025)
SN = {"both": "обе", "long": "лонг", "short": "шорт"}


def fmt(x: float, d: int = 2) -> str:
    return "—" if x is None or not np.isfinite(x) else f"{x:.{d}f}"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", nargs="+", required=True)
    ap.add_argument("--ref", required=True, help="тег:узел носителя")
    ap.add_argument("--placebo", nargs="*", default=[], help="тег:узел=тег_плацебо:узел_плацебо")
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="")
    a = ap.parse_args()
    R = pd.concat([pd.read_csv(os.path.join(BASE, p) if not p.startswith("/") else p) for p in a.report], ignore_index=True)
    rr, rn = a.ref.split(":")
    ref = {s: R[(R["run"] == rr) & (R["node"] == int(rn)) & (R["side"] == s)].iloc[0] for s in R["side"].unique()
           if len(R[(R["run"] == rr) & (R["node"] == int(rn)) & (R["side"] == s)])}
    plc: Dict[str, Dict] = {}
    for spec in a.placebo:
        k, v = spec.split("=")
        pt, pn = v.split(":")
        d = {}
        ps = os.path.join(BASE, "out", pt, "placebo_k2e_sum.csv")
        if os.path.exists(ps):
            s = pd.read_csv(ps)
            s = s[s["node"] == int(pn)]
            if len(s):
                d.update(k2=float(s["ret_K2e"].iloc[0]), p50=float(s["p50"].iloc[0]), p95=float(s["p95"].iloc[0]), pct=float(s["pct"].iloc[0]))
        pm = os.path.join(BASE, "out", pt, "placebo_ml.csv")
        if os.path.exists(pm):
            m = pd.read_csv(pm)
            m = m[(m["node"] == int(pn)) & (m["period"].astype(str).isin([str(y) for y in YRS]))]
            d["pf_years"] = int((m["pf_real"] > m["pf_p95"]).sum())
            d["sum_years"] = int((m["sum_real"] > m["sum_p95"]).sum())
        plc[k] = d
    lines = [f"# {a.title}" if a.title else "# Сводка ML-узлов", "",
             f"Носитель — {a.ref} (та же сторона). PF / Σ — 36 пар, IS 2022–2025; K2′ — доход на K2′ (USDT/год ÷ (пик маржи + 2 × DD эквити)); доля вето — 1 − N/N носителя.", "",
             "| узел | сторона | PF 22 / 23 / 24 / 25 | ср / мин | лет PF > носителя | USDT/год (Δ) | N/год (вето) | DD закр. / экв. | K2′ | ориент. | 2026 Σ / PF | плацебо K2′ факт / p95 (перц.) · лет PF > p95 |",
             "|---|---|---|---|---:|---|---|---|---:|:-:|---|---|"]
    for _, r in R.iterrows():
        s = r["side"]
        f = ref.get(s)
        pfs = [r[f"PF{y}_36"] for y in YRS]
        up = sum(1 for y in YRS if f is not None and r[f"PF{y}_36"] > f[f"PF{y}_36"]) if f is not None else 0
        is_ref = r["run"] == rr and int(r["node"]) == int(rn)
        veto = (1.0 - r["N_y_36"] / f["N_y_36"]) if f is not None and f["N_y_36"] > 0 else float("nan")
        du = r["usd_y_36"] - f["usd_y_36"] if f is not None else float("nan")
        ori = "✓" if (r["PFavg_36"] > 1.25 and r["PFmin_36"] > 0.9) else "✗"
        key = f"{r['run']}:{int(r['node'])}"
        pl = plc.get(key, {}) if s == "both" else {}
        pls = (f"{fmt(pl.get('k2'), 1)} / {fmt(pl.get('p95'), 1)} % ({fmt(pl.get('pct'), 0)}) · {pl.get('pf_years', '—')} / 4" if pl else "")
        lines.append(f"| {key} {str(r['label'])[:70]} | {SN.get(s, s)} | {' / '.join(fmt(x) for x in pfs)} | {fmt(r['PFavg_36'])} / {fmt(r['PFmin_36'])} | "
                     f"{'—' if is_ref else f'{up} / 4'} | {r['usd_y_36']:+.0f} ({'—' if is_ref else f'{du:+.0f}'}) | {r['N_y_36']:.0f} "
                     f"({'—' if is_ref else fmt(100 * veto, 0) + ' %'}) | {r['DD_36']:.0f} / {fmt(r['DDe_36'], 0)} | {fmt(r['ret_K2e_36'], 1)} % | {ori} | "
                     f"{r['S2026_36']:+.0f} / {fmt(r['PF2026_36'])} | {pls} |")
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    open(os.path.join(BASE, a.out), "w").write("\n".join(lines) + "\n")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
