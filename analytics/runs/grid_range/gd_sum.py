"""
Grid 1h / 2h / 4h, часть 6 (бриф `agent/factory/briefs/Grid_1h4h_P6_2026-10.md` §3 «Метрики»): компактная сводка отчётов `gs_report.py` (report*.csv) и плацебо `gs_plc.py`
(placebo.csv) — строка на узел × сторону: PF 22–25, ср / мин, ориентиры, USDT/год, N/год, DD закр. / экв., K2′, 2026 Σ / PF, ось 10 / 26 (лет PF выше опоры), плацебо (лет PF / Σ > p95);
деньги узла к опоре (%, та же сторона). Узлы — по списку «тег#узел» или все.
    python analytics/runs/grid_range/gd_sum.py --report out/d_1/report_k.csv --ref 0 --nodes 0 1 2 3 4 --placebo out/d_1/placebo.csv --out out/d_1/sum_k
"""
from __future__ import annotations

import argparse
import os
from typing import List, Optional

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
SIDES = {"both": "обе", "long": "лонг", "short": "шорт"}


def f2(x: float) -> str:
    return "—" if x is None or not np.isfinite(x) else (f"{x:.2f}" if abs(x) < 100 else "∞")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--report", required=True)
    ap.add_argument("--ref", type=int, default=0)
    ap.add_argument("--nodes", nargs="*", type=int, default=None)
    ap.add_argument("--placebo", default="")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    r = pd.read_csv(os.path.join(BASE, a.report))
    pl: Optional[pd.DataFrame] = pd.read_csv(os.path.join(BASE, a.placebo)) if a.placebo and os.path.exists(os.path.join(BASE, a.placebo)) else None
    nodes = a.nodes if a.nodes else sorted(r["node"].unique())
    L: List[str] = ["| узел | стор. | PF 22 / 23 / 24 / 25 | ср / мин | ор. | USDT/год (к опоре) | N/год | DD закр. / экв. | K2′ | 2026 Σ / PF | ось 10 / 26 | плц PF / Σ |",
                    "|---|---|---|---|---|---|---:|---|---:|---|---|---|"]
    for k in nodes:
        for sd in ("both", "long", "short"):
            x = r[(r["node"] == k) & (r["side"] == sd)]
            if x.empty:
                continue
            x = x.iloc[0]
            ref = r[(r["node"] == a.ref) & (r["side"] == sd)]
            rel = f" ({x['usd_y_36'] / ref.iloc[0]['usd_y_36']:.0%})" if not ref.empty and ref.iloc[0]["usd_y_36"] else ""
            pfs = " / ".join(f2(x[f"PF{y}_36"]) for y in (2022, 2023, 2024, 2025))
            plc = "—"
            if pl is not None:
                p = pl[(pl["node"] == k) & (pl["side"] == SIDES[sd])]
                if not p.empty:
                    plc = f"{int(p.iloc[0]['years_pf_above'])} / {int(p.iloc[0]['years_s_above'])}"
            lab = str(x["label"])[:70]
            L.append(f"| {k} {lab} | {SIDES[sd]} | {pfs} | {f2(x['PFavg_36'])} / {f2(x['PFmin_36'])} | {'✓' if bool(x.get('orient', False)) else '✗'} | "
                     f"{x['usd_y_36']:+.0f}{rel} | {x['N_y_36']:.0f} | {x['DD_36']:.0f} / {x['DDe_36']:.0f} | {x['ret_K2e_36']:.1f} % | "
                     f"{x['S2026_36']:+.0f} / {f2(x['PF2026_36'])} | {x.get('axis_10', '—')} / {x.get('axis_26', '—')} | {plc} |")
    txt = "\n".join(L) + "\n"
    with open(os.path.join(BASE, a.out + ".md"), "w") as fh:
        fh.write(txt)
    print(txt)


if __name__ == "__main__":
    main()
