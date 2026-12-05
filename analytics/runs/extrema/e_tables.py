#!/usr/bin/env python3
"""
Extrema_Swing цикл 5 — компактные таблицы ступеней e2 / e3 (бриф `agent/factory/briefs/Extrema_Swing_v5_2026-10.md` §3): каждый узел
против опорного узла на тех же входах (тот же сетап, ТФ, стоп, барьер; выход — тейк 2R): Σ / PF / N по годам, USDT в год, PF ср / мин,
WR, средний плюс / минус, медиана удержания, доли выходов по причинам, maxDD K2′, доход на капитал × 3, контроль (а) — лет IS с
средней сделкой выше p95, и правило «улучшение» §3 e2: PF не ниже опорного в ≥ 3 годах IS из 4 **и** (средний минус меньше **или**
WR выше; по IS) **и** (а) ≥ p95 в ≥ 3 годах.

Запуск (ВПС2, контейнер): python3 analytics/runs/extrema/e_tables.py --dir runs/extrema/z/e2 --tag e2 --xctl e2x --out runs/extrema/z/e2/table_e2.md
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.extrema import z_stand as zs  # noqa: E402
from analytics.signals import mr_core as mc  # noqa: E402

IS_YEARS = (2022, 2023, 2024, 2025)
REF_NAMES = {("2h", "M:e200_4h,rt:fake"): "R1 · 2h · крест", ("2h", "M:e200_4h,rg:off,rt:fake"): "R2 · 2h · без креста",
             ("4h", "M:e200_4h,rg:off,rt:fake,tr:c"): "R3 · 4h · без креста"}
TP_WORDS = {"r2": "тейк 2R (опорный)", "e1": "возврат над EMA200 4h", "e1t": "возврат над EMA200 4h + 0.25 ATR_d", "e2_50": "цель EMA50 4h",
            "e2_100": "цель EMA100 4h", "e3": "EMA50 × EMA200 4h вверх", "e3f": "EMA20 × EMA50 ТФ входа вверх",
            "st10_3": "супертренд (10, 3) ТФ входа", "st20_5": "супертренд (20, 5) ТФ входа", "st4h": "супертренд (10, 3) 4h",
            "p1r": "50 % у 1R + безубыток, остаток 2R", "p2rt": "50 % у 2R, остаток трейлинг ZigZag", "rev": "обратный сигнал ТФ входа",
            "revh": "обратный сигнал 4h", "r3": "тейк 3R", "trail": "трейлинг ZigZag"}
WHY = ("stop", "take", "rule", "barrier", "eod", "trail")


def words(tp: str, ix: str = "off", sz: str = "off") -> str:
    """Выход словами + слой «интра» (ix) / «сайзинг» (sz)."""
    s = " + ".join(TP_WORDS.get(x, x) for x in tp.split("+"))
    if ix in ("1h", "15m"):
        s += f" · исполнение {ix}"
    elif ix.startswith("cor") or ix.startswith("crs"):
        s += (f" · коридор{' (консерв.)' if ix.startswith('crs') else ' (XLM дословно)'} откат {int(ix[3:6]) / 100:.2f} R / "
              f"цель {int(ix[7:]) / 10:.1f} R")
    elif ix.startswith("ib"):
        s += f" · интра-вход по закрытиям {ix[2:]}"
    if sz != "off":
        s += f" · сайзинг {sz}"
    return s


def node_stats(nid: str, m: Dict, tr: pd.DataFrame, tf: str) -> Dict:
    """Сводка узла по метрикам JSON и сделкам IS."""
    Y = m["years"]
    x = tr[tr["year"].isin(IS_YEARS)]
    pnl = x["pnl"]
    win, loss = pnl[pnl > 0], pnl[pnl <= 0]
    hours = (pd.to_datetime(x["exit_time"], utc=True) - pd.to_datetime(x["entry_time"], utc=True)).dt.total_seconds() / 3600.0
    w = x["why"].value_counts(normalize=True)
    return {"years": Y, "usdt": m["usdt_per_year"], "pf_mean": m["pf_mean"], "pf_min": m["pf_min"], "cls": m["cls"],
            "wr": float((pnl > 0).mean()), "avg_win": float(win.mean()) if len(win) else np.nan,
            "avg_loss": float(loss.mean()) if len(loss) else np.nan, "hold_med": float(hours.median()),
            "why": {WHY[int(k)]: float(v) for k, v in w.items()}, "dd": m["dd_k2_is"], "cap3": m["ret_cap3"], "n_is": int(len(x))}


def main() -> None:
    ap = argparse.ArgumentParser(description="Extrema цикл 5 — таблицы e2 / e3")
    ap.add_argument("--dir", required=True)
    ap.add_argument("--tag", required=True, help="теги nodes_<tag>.json / trades_<tag>.parquet через запятую")
    ap.add_argument("--xctl", default="", help="теги xctl_<tag>.json через запятую")
    ap.add_argument("--refs", default="", help="JSON / parquet опорных узлов, если их нет в --tag (тег)")
    ap.add_argument("--out", required=True)
    ap.add_argument("--rule", default="e2", choices=("e2", "e3"), help="e2 — минус меньше ИЛИ WR выше; e3 — И")
    a = ap.parse_args()
    d = Path(a.dir)
    res: Dict = {}
    trs: List[pd.DataFrame] = []
    for tg in [t for t in a.tag.split(",") if t]:
        res.update(json.loads((d / f"nodes_{tg}.json").read_text(encoding="utf-8")))
        trs.append(pd.read_parquet(d / f"trades_{tg}.parquet"))
    if a.refs:                                                           # опорные узлы (tp=r2) из другого тега: dir/тег
        rd, rt = (Path(a.refs.rsplit("/", 1)[0]), a.refs.rsplit("/", 1)[1]) if "/" in a.refs else (d, a.refs)
        rj = json.loads((rd / f"nodes_{rt}.json").read_text(encoding="utf-8"))
        keep = [k for k in rj if zs.parse_node(k)["tp"] == "r2"]
        res.update({k: rj[k] for k in keep})
        rtr = pd.read_parquet(rd / f"trades_{rt}.parquet")
        trs.append(rtr[rtr["node"].isin(keep)])
    tr_all = pd.concat(trs, ignore_index=True)
    xct: Dict = {}
    for tg in [t for t in a.xctl.split(",") if t]:
        p = d / f"xctl_{tg}.json"
        if p.exists():
            xct.update(json.loads(p.read_text(encoding="utf-8")))
    groups: Dict[str, List[str]] = {}
    for nid in res:
        nd = zs.parse_node(nid)
        ref = zs.node_id(nd["z"], nd["v"], tf=nd["tf"], sd=nd["sd"], st=nd["st"], tp="r2", bh=nd["bh"], lim=nd["lim"])
        groups.setdefault(ref, []).append(nid)
    md: List[str] = []
    verdict: Dict[str, Dict] = {}
    for ref, nids in groups.items():
        rnd = zs.parse_node(ref)
        name = REF_NAMES.get((rnd["tf"], rnd["v"]), rnd["v"])
        if ref not in res:
            continue
        S = {nid: node_stats(nid, res[nid], tr_all[tr_all["node"] == nid], rnd["tf"]) for nid in nids if res[nid].get("cls") != "empty"}
        R = S[ref]
        md.append(f"## {name} — выходы против опорного 2R на тех же входах (36 пар, стейк 100 × 3, лимит 0; годы — Σ USDT / PF / N)\n")
        md.append("| выход | 2022 | 2023 | 2024 | 2025 | 2026 | USDT/год | PF ср | PF мин | WR | ср. плюс | ср. минус | удерж., ч (медиана) | "
                  "стоп / тейк / правило / барьер / перенесённый стоп | DD K2′ | капитал ×3 | PF ≥ опорн. (лет) | (а) ≥ p95 | улучшение |")
        md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        order = [ref] + sorted([x for x in S if x != ref], key=lambda x: -S[x]["pf_mean"])
        for nid in order:
            s = S[nid]
            Y = s["years"]
            cells = [f"{Y[str(y)]['sum']:+.0f} / {Y[str(y)]['pf']:.2f} / {Y[str(y)]['n']}" for y in (2022, 2023, 2024, 2025, 2026)]
            w = s["why"]
            ws = " / ".join(f"{w.get(k, 0):.2f}" for k in ("stop", "take", "rule", "barrier", "trail"))
            pn = zs.parse_node(nid)
            tp = pn["tp"]
            if nid == ref:
                ge, xa, imp = "—", "—", "—"
            else:
                ge_n = sum(Y[str(y)]["pf"] >= R["years"][str(y)]["pf"] for y in IS_YEARS)
                if a.rule == "e3":                                       # e3: средний минус меньше И WR выше (бриф v5 §3 e3)
                    better = (abs(s["avg_loss"]) < abs(R["avg_loss"])) and (s["wr"] > R["wr"])
                else:
                    better = (abs(s["avg_loss"]) < abs(R["avg_loss"])) or (s["wr"] > R["wr"])
                xa_n = xct.get(nid, {}).get("years_gt95")
                ok = ge_n >= 3 and better and (xa_n is not None and xa_n >= 3)
                ge, xa = f"{ge_n} / 4", ("—" if xa_n is None else f"{xa_n} / 4")
                imp = "✅" if ok else "✗"
                verdict[nid] = {"pf_ge_years": int(ge_n), "loss_or_wr_better": bool(better), "xctl_years": xa_n, "improvement": bool(ok),
                                "usdt": s["usdt"], "pf_mean": s["pf_mean"], "pf_min": s["pf_min"], "cls": s["cls"]}
            md.append(f"| {words(tp, pn['ix'], pn['sz'])} | " + " | ".join(cells) + f" | {s['usdt']:+.0f} | {s['pf_mean']:.2f} | {s['pf_min']:.2f} | "
                      f"{100 * s['wr']:.0f} % | {s['avg_win']:+.1f} | {s['avg_loss']:+.1f} | {s['hold_med']:.0f} | {ws} | {s['dd']:.0f} | "
                      f"{100 * s['cap3']:.1f} % | {ge} | {xa} | {imp} |")
        md.append("")
    txt = "\n".join(md)
    Path(a.out).write_text(txt + "\n", encoding="utf-8")
    Path(a.out).with_suffix(".json").write_text(json.dumps(verdict, ensure_ascii=False, indent=1), encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
