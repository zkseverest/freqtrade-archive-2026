#!/usr/bin/env python3
"""
Extrema_Swing цикл 5 — e7 (бриф `agent/factory/briefs/Extrema_Swing_v5_2026-10.md` §3 e7): таблицы лучших узлов стенда цикла в формате пользователя —
«Узел (словами), направление, ТФ, 2022, 2023, 2024, 2025, 2026 (Σ / PF / N), USDT в год, PF ср, PF мин, DD, Капитал ×3, Топ-10 дней, WR, средний минус,
удержание» — сортировки по PF среднему и PF минимальному (класс B и выше, N ≥ 100 в каждом году IS).

    python3 analytics/runs/extrema/e7_top.py --sets runs/extrema/z/e2:e2,runs/extrema/z/e3:e3,runs/extrema/z/e4:e4,runs/extrema/z/e4:e4c \
        --size runs/extrema/z/e5/size_e5a.json,runs/extrema/z/e5/size_e5b.json --out runs/extrema/z/e7/top_e7.md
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

from analytics.runs.extrema import e_tables as et  # noqa: E402
from analytics.runs.extrema import z_stand as zs  # noqa: E402

YEARS = (2022, 2023, 2024, 2025, 2026)
REF = {("2h", "M:e200_4h,rt:fake"): "R1 · крест", ("2h", "M:e200_4h,rg:off,rt:fake"): "R2 · без креста",
       ("4h", "M:e200_4h,rg:off,rt:fake,tr:c"): "R3 · без креста · закрытие под M"}
SZW = {"s1a": "риск-паритет 0.5–2", "s1b": "риск-паритет 0.25–4", "s2a": "1 / ATR % 0.5–2", "s2b": "1 / ATR % 0.25–4",
       "s3w": "недельный тренд", "s3wr": "недельный тренд наоборот (контроль)", "s3d": "дневной тренд", "s3dr": "дневной тренд наоборот (контроль)",
       "s4": "глубина под средней", "s4r": "глубина наоборот (контроль)"}


def name(nid: str) -> str:
    nd = zs.parse_node(nid)
    base = REF.get((nd["tf"], nd["v"]), nd["v"])
    s = f"{base} · {et.words(nd['tp'], nd['ix'], 'off')}"
    if nd["sz"] != "off":
        s += f" · сайзинг: {SZW.get(nd['sz'], nd['sz'])}"
    return s


def row(nid: str, m: Dict, tr: pd.DataFrame | None) -> Dict:
    nd = zs.parse_node(nid)
    Y = m["years"]
    r = {"id": nid, "name": name(nid), "tf": nd["tf"], "cells": [f"{Y[str(y)]['sum']:+.0f} / {Y[str(y)]['pf']:.2f} / {Y[str(y)]['n']}" for y in YEARS],
         "usdt": m.get("usdt_per_year", m.get("usdt")), "pf_mean": m["pf_mean"], "pf_min": m["pf_min"], "dd": m.get("dd_k2_is", m.get("dd")),
         "cap3": m.get("ret_cap3", m.get("cap3")), "top10": m.get("top10_days_share", np.nan), "cls": m.get("cls", ""),
         "n_min": min(Y[str(y)]["n"] for y in YEARS[:4]), "wr": np.nan, "loss": np.nan, "hold": np.nan}
    if tr is not None and len(tr):
        x = tr[tr["year"].isin(YEARS[:4])]
        r["wr"] = float((x["pnl"] > 0).mean())
        r["loss"] = float(x.loc[x["pnl"] <= 0, "pnl"].mean())
        r["hold"] = float(((pd.to_datetime(x["exit_time"], utc=True) - pd.to_datetime(x["entry_time"], utc=True)).dt.total_seconds() / 3600).median())
    return r


def md_table(rows: List[Dict], title: str) -> List[str]:
    out = [f"*{title}*\n", "| # | Узел (словами) | направление | ТФ | 2022 | 2023 | 2024 | 2025 | 2026 | USDT в год | PF ср | PF мин | DD | Капитал ×3 | "
           "Топ-10 дней | WR | средний минус | удержание, ч |", "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for i, r in enumerate(rows, 1):
        f = (lambda v, s: "—" if v is None or (isinstance(v, float) and not np.isfinite(v)) else s.format(v))
        out.append(f"| {i} | {r['name']} | шорт | {r['tf']} | " + " | ".join(r["cells"]) + f" | {r['usdt']:+.0f} | {r['pf_mean']:.2f} | {r['pf_min']:.2f} | "
                   f"{r['dd']:.0f} | {100 * r['cap3']:.1f} % | {f(r['top10'], '{:.0%}')} | {f(r['wr'], '{:.0%}')} | {f(r['loss'], '{:+.1f}')} | {f(r['hold'], '{:.0f}')} |")
    return out + [""]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--sets", required=True, help="dir:tag через запятую (nodes_<tag>.json + trades_<tag>.parquet)")
    ap.add_argument("--size", default="", help="size_*.json через запятую (сайзинг; WR / минус / удержание — у контроля те же входы)")
    ap.add_argument("--n", type=int, default=10)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    rows: Dict[str, Dict] = {}
    for st in a.sets.split(","):
        d, tg = st.split(":")
        res = json.loads((Path(d) / f"nodes_{tg}.json").read_text(encoding="utf-8"))
        tp = Path(d) / f"trades_{tg}.parquet"
        tr = pd.read_parquet(tp) if tp.exists() else None
        for nid, m in res.items():
            if m.get("cls") in ("empty", None):
                continue
            rows[nid] = row(nid, m, None if tr is None else tr[tr["node"] == nid])
    for fp in [x for x in a.size.split(",") if x]:
        res = json.loads(Path(fp).read_text(encoding="utf-8"))
        for base, rr in res.items():
            nd = zs.parse_node(base)
            for kind, r in rr["rows"].items():
                if kind == "ctl":
                    continue
                nid = zs.node_id(nd["z"], nd["v"], tf=nd["tf"], sd=nd["sd"], st=nd["st"], tp=nd["tp"], bh=nd["bh"], lim=nd["lim"], sz=kind)
                Y = r["years"]
                pfs = [Y[str(y)]["pf"] for y in YEARS[:4]]
                ns = [Y[str(y)]["n"] for y in YEARS[:4]]
                cls = "A" if min(ns) >= 100 and min(pfs) >= 1.2 else ("B" if min(ns) >= 100 and sum(p >= 1 for p in pfs) >= 3 and np.mean(pfs) >= 1 else "info")
                m = {"years": Y, "usdt_per_year": r["usdt"], "pf_mean": r["pf_mean"], "pf_min": r["pf_min"], "dd_k2_is": r["dd"], "ret_cap3": r["cap3"], "cls": cls}
                rows[nid] = row(nid, m, None)
    # вне таблиц: коридор XLM дословно (заглядывание на баре стопа основной — журнал §6 e4) и контрольные направления сайзинга «наоборот»
    def legit(r: Dict) -> bool:
        nd = zs.parse_node(r["id"])
        return not nd["ix"].startswith("cor") and nd["sz"] not in ("s3wr", "s3dr", "s4r")
    ok = [r for r in rows.values() if r["cls"] in ("A", "B") and r["n_min"] >= 100 and legit(r)]
    md = [f"# e7 — лучшие узлы стенда цикла 5 (36 пар, шорт, стейк 100 × 3, лимит 0; классы A / B, N ≥ 100 в каждом году IS; всего узлов {len(rows)}, "
          f"A / B без коридора XLM дословно и контролей «наоборот» — {len(ok)}). Сайзинг — средний стейк 100 на принятых сделках IS; WR / минус / удержание "
          f"у сайзинга — как у узла без сайзинга (те же сделки)\n"]
    md += md_table(sorted(ok, key=lambda r: -r["pf_mean"])[:a.n], "По PF среднему по годам IS")
    md += md_table(sorted(ok, key=lambda r: (-r["pf_min"], -r["pf_mean"]))[:a.n], "По PF минимальному (худший год IS)")
    md += md_table(sorted(ok, key=lambda r: -r["cap3"])[:a.n], "По доходу на капитал × 3")
    Path(a.out).parent.mkdir(parents=True, exist_ok=True)
    Path(a.out).write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
