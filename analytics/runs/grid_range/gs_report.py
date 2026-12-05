"""
Grid 1h / 4h, часть 4 (бриф `agent/factory/briefs/Grid_1h4h_P4_2026-10.md` §2–§3): отчёт по прогонам стенда-цепочкам 2022–2026 на 36 парах — метрики узла
по СТОРОНАМ (обе / лонг / шорт; сделки одной цепочки «обе стороны», разложенные по стороне) и подмножествам 36 / 10 / 26 (функции `gp_report.metrics`:
PF по годам, ср / мин, гейт M, класс A, USDT/год, N/год, DD закр. / экв., пик маржи, K2 / K2′, стопы, издержки / валовая, 2026).
Добавлено: Σ и N по годам, «ориентиры» пользователя (PF ср > 1.25 и PF мин > 0.9), ось против опоры --ref (лет из 4 с PF выше опоры на 10 и на 26 — по той же стороне).
    python analytics/runs/grid_range/gs_report.py --runs s_1a s_1b=nodes_tag --ref s_1a:0 --out out/s_1/report --title "…" [--eq-sub] [--sides both,long,short]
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
from analytics.runs.grid_range.gp_concur import fnum, load_series  # noqa: E402
from analytics.runs.grid_range.gp_report import SUB, YEARS, metrics  # noqa: E402
from analytics.runs.grid_range.gt_report import pf  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
SIDE = {"both": None, "long": 1, "short": -1}
SIDE_RU = {"both": "обе", "long": "лонг", "short": "шорт"}


def side_cut(t: pd.DataFrame, s: str) -> pd.DataFrame:
    return t if SIDE[s] is None else t[t["side"] == SIDE[s]]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--ref", default="")
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="")
    ap.add_argument("--eq-sub", action="store_true", help="эквити и на подмножествах 10 / 26 (дольше)")
    ap.add_argument("--sides", default="both,long,short")
    a = ap.parse_args()
    sides = a.sides.split(",")
    nodes: List[Dict] = []
    for spec in a.runs:
        if spec.startswith("zip:"):                                 # часть 4, блок R: сделки freqtrade «zip:<подпись>=<путь от /home/dev/trade>[+<путь>…]»
            lab, path = spec[4:].split("=", 1)
            nodes.append({"run": f"zip:{path}", "node": 0, "label": lab})
            continue
        tag, ntag = spec.split("=", 1) if "=" in spec else (spec, spec)
        tp = os.path.join(BASE, f"nodes_{ntag}_tags.json")
        tags = json.load(open(tp)) if os.path.exists(tp) else []
        nn = len(pd.read_csv(os.path.join(BASE, "out", tag, "nodes.csv")))
        for k in range(nn):
            nodes.append({"run": tag, "node": k, "label": tags[k] if k < len(tags) else f"{tag}#{k}"})
    ref_run, ref_node = (a.ref.split(":") if a.ref else (nodes[0]["run"], "0"))
    T: Dict = {}
    for nd in nodes:
        src = nd["run"] if nd["run"].startswith("zip:") else f"stand:{nd['run']}:{nd['node']}"
        _, t = load_series(f"x={src}")
        T[(nd["run"], nd["node"])] = t
    tr_ref = T[(ref_run, int(ref_node))]
    rows = []
    for nd in nodes:
        t0 = T[(nd["run"], nd["node"])]
        for s in sides:
            t = side_cut(t0, s)
            row = {"run": nd["run"], "node": nd["node"], "label": nd["label"], "side": s}
            for sub, pl in SUB.items():
                ts = t[t["pair"].isin(pl)]
                m = metrics(ts, eq_on=(sub == "36" or a.eq_sub)) if len(ts) else {}
                row.update({f"{k}_{sub}": v for k, v in m.items()})
                ti = ts[ts["year"].isin(YEARS)]
                for y in YEARS:
                    row[f"S{y}_{sub}"] = float(ti.loc[ti["year"] == y, "pnl"].sum())
                    row[f"N{y}_{sub}"] = int((ti["year"] == y).sum())
                if sub in ("10", "26"):
                    rr = side_cut(tr_ref, s)
                    rr = rr[rr["pair"].isin(pl) & rr["year"].isin(YEARS)]
                    row[f"axis_{sub}"] = int(sum(pf(ti.loc[ti["year"] == y, "pnl"]) > pf(rr.loc[rr["year"] == y, "pnl"]) for y in YEARS))
            pfa, pfm = row.get("PFavg_36", np.nan), row.get("PFmin_36", np.nan)
            row["orient"] = bool(np.isfinite(pfa) and np.isfinite(pfm) and pfa > 1.25 and pfm > 0.9)
            rows.append(row)
    R = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    R.to_csv(os.path.join(BASE, a.out + ".csv"), index=False)

    def g(r: Dict, k: str, nd: int = 2) -> str:
        v = r.get(k, np.nan)
        return fnum(v, nd) if isinstance(v, (int, float, np.floating)) else "—"

    L = [f"# {a.title or a.out}", "",
         f"Опора оси — {ref_run}:{ref_node} (та же сторона). Стенд slip 0.02 %, комиссия 0.06 % × 2, фандинг; стейк 100 × 3 на ногу; IS 2022–2025, 2026 — входы по 13.10 "
         "(цепочка одним прогоном). Стороны — сделки цепочки «обе стороны», разложенные по стороне (у узлов «только лонг / шорт» — своя цепочка). "
         "Ориентиры пользователя: PF ср > 1.25 и PF мин > 0.9 (не пороги). Издержки / валовая — комиссия и проскальзывание ног к валовой прибыли.", "",
         "| узел | сторона | PF 36: 22 / 23 / 24 / 25 | ср / мин | ориент. | гейт M | Σ 22 / 23 / 24 / 25 | USDT/год | N/год | DD закр. / экв. | пик маржи | K2′ | "
         "стопы % | изд. % вал. | 2026 Σ / PF | ось 10 / 26 |",
         "|---|---|---|---|---|---|---|---:|---:|---|---:|---:|---:|---:|---|---|"]
    for r in rows:
        if not np.isfinite(r.get("usd_y_36", np.nan)):
            L.append(f"| {r['run']}#{r['node']} {r['label']} | {SIDE_RU[r['side']]} | нет сделок |||||||||||||")
            continue
        L.append(f"| {r['run']}#{r['node']} {r['label']} | {SIDE_RU[r['side']]} | {g(r, 'PF2022_36')} / {g(r, 'PF2023_36')} / {g(r, 'PF2024_36')} / {g(r, 'PF2025_36')} | "
                 f"{g(r, 'PFavg_36')} / {g(r, 'PFmin_36')} | {'✓' if r['orient'] else '✗'} | {'✓' if r.get('gateM_36') else ('A' if r.get('classA_36') else '✗')} | "
                 f"{r['S2022_36']:+.0f} / {r['S2023_36']:+.0f} / {r['S2024_36']:+.0f} / {r['S2025_36']:+.0f} | {r['usd_y_36']:+.0f} | {r['N_y_36']:.0f} | "
                 f"{r['DD_36']:.0f} / {g(r, 'DDe_36', 0)} | {r['mrg_36']:.0f} | {g(r, 'ret_K2e_36', 1)} % | {g(r, 'stop_36', 1)} | {g(r, 'cost_share_36', 0)} | "
                 f"{r['S2026_36']:+.0f} / {g(r, 'PF2026_36')} | {r.get('axis_10', '—')} / {r.get('axis_26', '—')} |")
    L += ["", "**Подмножества 10 / 26 (PF 22 / 23 / 24 / 25 · ср / мин · USDT/год):**", "", "| узел | сторона | 10 | 26 |", "|---|---|---|---|"]
    for r in rows:
        c = []
        for sub in ("10", "26"):
            if not np.isfinite(r.get(f"usd_y_{sub}", np.nan)):
                c.append("—")
                continue
            c.append(f"{g(r, f'PF2022_{sub}')} / {g(r, f'PF2023_{sub}')} / {g(r, f'PF2024_{sub}')} / {g(r, f'PF2025_{sub}')} · {g(r, f'PFavg_{sub}')} / "
                     f"{g(r, f'PFmin_{sub}')} · {r[f'usd_y_{sub}']:+.0f}")
        L.append(f"| {r['run']}#{r['node']} | {SIDE_RU[r['side']]} | " + " | ".join(c) + " |")
    with open(os.path.join(BASE, a.out + ".md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"готово: {a.out}.md ({len(nodes)} узлов × {len(sides)} сторон)")


if __name__ == "__main__":
    main()
