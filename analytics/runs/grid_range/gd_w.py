"""
Grid 1h / 2h / 4h, часть 6, d·w (решение пользователя 27.10 ≈ 13:40 UTC, §7 отчёта d п. 1): ось «ширина области ≥ w ATR» на 2h — оценка по четырём мерам вместе:
  (1) контроль по Σ — лет 2022–2025, где Σ узла выше p95 случайного фильтра той же доли (mfilt_rnd 200);   (2) контроль по PF — то же по PF;
  (3) 2026 Σ (лонг / шорт) — против опоры и против контроля (медиана розыгрышей, перцентиль факта);
  (4) просадка закрытая (дневная) и по эквити (часовая, с открытыми ногами), IS 2022–2025 — против опоры и против контроля (медиана; перцентиль — доля розыгрышей с БОЛЬШЕЙ просадкой);
  + K2′ (доход на пик маржи + 2 × DD эквити) и USDT/год. Правило «все четыре не хуже» (зафиксировано до чисел): (1) ≥ 3 / 4 лет; (2) ≥ 3 / 4 лет; (3) 2026 Σ ≥ опоры и ≥ медианы
  контроля; (4) DD закр. и DD экв. ≤ опоры и ≤ медианы контроля. Без слоёв — плечо 3, без лимита (метрики `gp_report.metrics`, как отчёты стенда); со слоями — `gd_pf` по готовым
  сделкам (К1 — фикс 5 · лимит 8; № 1 — от ATR ≤ 10 · лимит 6; № 1 + слои bot50 — от ATR ≤ 10 · лимит 4), контроль со слоями — у № 1 · ≥ 4 и № 1 + слои bot50 · ≥ 4 (те же 200 розыгрышей).
Стадии: --stage lev3 — метрики плеча 3 (факт, опоры, розыгрыши) → out/d_w/w_lev3.csv; сделки для слоёв → out/d_wdraw/trades.feather; спецификация gd_specs/d_wpf.json;
        --stage final — таблица out/d_w/w_table.md (+ csv) из w_lev3.csv и out/d_wpf/pf.csv.
    bash runs/grid_1h4h_p6/run_py.sh analytics/runs/grid_range/gd_w.py --stage lev3
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from multiprocessing import Pool
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics/runs/grid_range")
from analytics.runs.grid_range import gp_concur as gcn  # noqa: E402
from analytics.runs.grid_range.gp_report import metrics  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
OUT = os.path.join(BASE, "out", "d_w")
Y = [2022, 2023, 2024, 2025]
NK = 10
FAM = {k: ("K1" if k <= 4 else ("N1" if k <= 8 else "N1b")) for k in range(NK)}
OPORA = {"K1": "d_0a:0", "N1": "d_0a:1", "N1b": "d_4as:0"}
STOP_FROM = {"K1": ("d_0a", 0), "N1": ("d_0a", 1), "N1b": ("d_4a", 0)}
LAYER = {"K1": ("5", 8, "фикс 5 · лимит 8"), "N1": ("atr10", 6, "от ATR ≤ 10 · лимит 6"), "N1b": ("atr10", 4, "от ATR ≤ 10 · лимит 4 (слои bot50)")}
CTRL_LAYERED = (6, 9)
COLS = ["pair", "side", "open", "dur_h", "year", "pnl", "reason", "legs_h", "entries"]


def frame(t: pd.DataFrame) -> pd.DataFrame:
    """Сделки в формате `gp_concur.load_series` (окно входов, молодые пары, час входа / выхода)."""
    t = t[t["pair"].isin(gcn.ALL36)].copy()
    t["open"] = pd.to_datetime(t["open"], utc=True)
    t = t[(t["open"] >= gcn.T0) & (t["open"] < gcn.TE)]
    fy = t["pair"].map(gcn.FIRST_YEAR).fillna(2022).astype(int)
    t = t[t["open"].dt.year >= fy].copy()
    t["close"] = t["open"] + pd.to_timedelta(t["dur_h"].astype(float), unit="h")
    t["a"] = ((t["open"] - gcn.T0).dt.total_seconds() // 3600).astype(int)
    t["b"] = ((t["close"] - gcn.T0).dt.total_seconds() // 3600).astype(int).clip(upper=gcn.NH - 1)
    t["legs_h"] = t["legs_h"].fillna("").astype(str)
    return t.sort_values(["open", "pair"], kind="mergesort").reset_index(drop=True)


def mrow(t: pd.DataFrame) -> Dict:
    r = metrics(t)
    for y in Y:
        r[f"S{y}"] = float(t.loc[t["year"] == y, "pnl"].sum())
    t6 = t[t["year"] == 2026]
    r["L_S2026"] = float(t6.loc[t6["side"] == 1, "pnl"].sum())
    r["S_S2026"] = float(t6.loc[t6["side"] == -1, "pnl"].sum())
    return r


def draws_node(args) -> List[Dict]:
    k, pl = args
    out = []
    for d, g in pl.groupby("draw"):
        r = mrow(frame(g))
        r.update({"kind": "draw", "node": k, "draw": int(d)})
        out.append(r)
    return out


def stage_lev3() -> None:
    os.makedirs(OUT, exist_ok=True)
    tr = pd.read_feather(os.path.join(BASE, "out", "d_w", "trades.feather"))
    pl = pd.read_feather(os.path.join(BASE, "out", "d_w", "placebo.feather"))
    rows: List[Dict] = []
    for fam, spec in OPORA.items():
        _, t = gcn.load_series(f"{fam}=stand:{spec}")
        r = mrow(t)
        r.update({"kind": "opora", "node": -1, "draw": -1, "fam": fam})
        rows.append(r)
    for k in range(NK):
        r = mrow(frame(tr[tr["node"] == k]))
        r.update({"kind": "fact", "node": k, "draw": -1, "fam": FAM[k]})
        rows.append(r)
    with Pool(4) as p:
        for res in p.imap_unordered(draws_node, [(k, pl[pl["node"] == k]) for k in range(NK)]):
            for r in res:
                r["fam"] = FAM[r["node"]]
            rows.extend(res)
    pd.DataFrame(rows).to_csv(os.path.join(OUT, "w_lev3.csv"), index=False)
    # сделки для слоёв: факт всех узлов (id k·1000 + 999), розыгрыши узлов CTRL_LAYERED (id k·1000 + draw)
    parts = []
    for k in range(NK):
        f = tr[tr["node"] == k][COLS].copy()
        f["node"] = k * 1000 + 999
        parts.append(f)
        if k in CTRL_LAYERED:
            g = pl[pl["node"] == k][COLS + ["draw"]].copy()
            g["node"] = k * 1000 + g["draw"].astype(int)
            parts.append(g.drop(columns=["draw"]))
    wd = pd.concat(parts, ignore_index=True)
    os.makedirs(os.path.join(BASE, "out", "d_wdraw"), exist_ok=True)
    wd.reset_index(drop=True).to_feather(os.path.join(BASE, "out", "d_wdraw", "trades.feather"))
    series: Dict[str, Dict] = {f"{fam}c": {"tf": "2h", "nodes": STOP_FROM[fam][0], "node": STOP_FROM[fam][1], "years": "2022-2026"} for fam in STOP_FROM}
    chains: List[Dict] = []
    for fam, spec in OPORA.items():
        series[f"op_{fam}"] = {"post": f"stand:{spec}", "tf": "2h", "stop_from": f"{fam}c"}
        lev, lim, _ = LAYER[fam]
        chains.append({"name": f"op|{fam}", "series": [f"op_{fam}"], "lev": lev, "liq": "path", "limit": lim, "prio": "rank"})
    for nid in sorted(wd["node"].unique()):
        k, d = int(nid) // 1000, int(nid) % 1000
        fam = FAM[k]
        lev, lim, _ = LAYER[fam]
        series[f"w{nid}"] = {"post": f"stand:d_wdraw:{nid}", "tf": "2h", "stop_from": f"{fam}c"}
        chains.append({"name": f"w|{k}|{d}", "series": [f"w{nid}"], "lev": lev, "liq": "path", "limit": lim, "prio": "rank"})
    json.dump({"series": series, "chains": chains}, open(os.path.join(BASE, "gd_specs", "d_wpf.json"), "w"), ensure_ascii=False, indent=0)
    print(f"готово: w_lev3.csv ({len(rows)} строк), d_wdraw ({len(wd)} сделок, {wd['node'].nunique()} рядов), d_wpf.json ({len(chains)} цепочек)", flush=True)


def stats(f: pd.Series, o: pd.Series, dr: pd.DataFrame) -> Dict:
    """Четыре меры узла f против опоры o и контроля dr (строки розыгрышей); dr пуст — только против опоры."""
    r: Dict = {"usd_y": f["usd_y"], "usd_rel": f["usd_y"] / o["usd_y"] if o["usd_y"] else np.nan, "PFmin": f["PFmin"], "PFmin_o": o["PFmin"],
               "S2026": f["S2026"], "L_S2026": f["L_S2026"], "S_S2026": f["S_S2026"], "S2026_o": o["S2026"],
               "DD": f["DD"], "DD_o": o["DD"], "DDe": f["DDe"], "DDe_o": o["DDe"], "K2e": f["ret_K2e"], "K2e_o": o["ret_K2e"], "n_draws": len(dr)}
    if len(dr):
        r["sig_years"] = int(sum(f[f"S{y}"] > np.nanquantile(dr[f"S{y}"], 0.95) for y in Y))
        r["pf_years"] = int(sum(f[f"PF{y}"] > np.nanquantile(dr[f"PF{y}"].replace(np.inf, 1e9), 0.95) for y in Y))
        r["S2026_c"] = float(dr["S2026"].median())
        r["S2026_pct"] = 100 * float((dr["S2026"] < f["S2026"]).mean())
        for m in ("DD", "DDe"):
            r[f"{m}_c"] = float(dr[m].median())
            r[f"{m}_pct"] = 100 * float((dr[m] > f[m]).mean())
        r["K2e_c"] = float(dr["ret_K2e"].median())
        r["K2e_pct"] = 100 * float((dr["ret_K2e"] < f["ret_K2e"]).mean())
        m1, m2 = r["sig_years"] >= 3, r["pf_years"] >= 3
        m3 = f["S2026"] >= o["S2026"] and f["S2026"] >= r["S2026_c"]
        m4 = f["DD"] <= o["DD"] and f["DDe"] <= o["DDe"] and f["DD"] <= r["DD_c"] and f["DDe"] <= r["DDe_c"]
        r.update({"m1": m1, "m2": m2, "m3": m3, "m4": m4, "all4": bool(m1 and m2 and m3 and m4)})
    else:
        m3 = f["S2026"] >= o["S2026"]
        m4 = f["DD"] <= o["DD"] and f["DDe"] <= o["DDe"]
        r.update({"m1": np.nan, "m2": np.nan, "m3": m3, "m4": m4, "all4": np.nan})
    return r


def stage_final() -> None:
    tags = json.load(open(os.path.join(BASE, "nodes_d_w_tags.json")))
    a = pd.read_csv(os.path.join(OUT, "w_lev3.csv"))
    b = pd.read_csv(os.path.join(BASE, "out", "d_wpf", "pf.csv"))
    b = b.rename(columns={"ret_K2e": "ret_K2e"})
    for y in Y:
        if f"S{y}" not in b.columns:
            b[f"S{y}"] = np.nan
    rows: List[Dict] = []
    for k in range(NK):
        fam = FAM[k]
        f = a[(a["kind"] == "fact") & (a["node"] == k)].iloc[0]
        o = a[(a["kind"] == "opora") & (a["fam"] == fam)].iloc[0]
        dr = a[(a["kind"] == "draw") & (a["node"] == k)]
        r = stats(f, o, dr)
        r.update({"node": k, "label": tags[k], "layers": "плечо 3, без лимита"})
        rows.append(r)
        bf = b[b["name"] == f"w|{k}|999"]
        bo = b[b["name"] == f"op|{fam}"]
        if len(bf) and len(bo):
            fb, ob = bf.iloc[0].copy(), bo.iloc[0].copy()
            for s in (fb, ob):
                s["L_S2026"], s["S_S2026"] = s.get("L_S2026", np.nan), s.get("S_S2026", np.nan)
            drb = b[b["name"].str.startswith(f"w|{k}|") & (b["name"] != f"w|{k}|999")] if k in CTRL_LAYERED else b.iloc[0:0]
            r2 = stats(fb, ob, drb)
            r2.update({"node": k, "label": tags[k], "layers": LAYER[fam][2]})
            rows.append(r2)
    T = pd.DataFrame(rows)
    T.to_csv(os.path.join(OUT, "w_table.csv"), index=False)

    def ok(x) -> str:
        return "—" if (isinstance(x, float) and np.isnan(x)) else ("✓" if bool(x) else "✗")

    L = ["# d·w — ось «ширина области ≥ w ATR» на 2h по четырём мерам (решение пользователя 27.10 ≈ 13:40 UTC)", "",
         "Контроль — случайный фильтр той же доли (`mfilt_rnd` 200); «лет» — из 2022–2025, где факт выше p95 розыгрышей; 2026 и просадки — узел / опора / медиана контроля "
         "(перцентиль: 2026 — доля розыгрышей ниже факта, DD — доля розыгрышей с большей просадкой); DD — IS 2022–2025.", "",
         "| узел | слои | Σ-контроль лет | PF-контроль лет | 2026 Σ (лонг / шорт) · опора · контроль p50 (перц.) | DD закр.: узел / опора / контроль p50 (перц.) | "
         "DD экв.: узел / опора / контроль p50 (перц.) | K2′: узел / опора / контроль p50 | USDT/год (к опоре) | PF мин (опора) | меры 1 / 2 / 3 / 4 | все четыре не хуже |",
         "|---|---|---|---|---|---|---|---|---|---|---|---|"]
    for r in T.itertuples():
        c = r.n_draws > 0

        def fmt(v, dig=0):
            return "—" if v is None or (isinstance(v, float) and np.isnan(v)) else f"{v:,.{dig}f}".replace(",", " ")
        L.append(f"| {r.label} | {r.layers} | {int(r.sig_years) if c else '—'} | {int(r.pf_years) if c else '—'} | "
                 f"{r.S2026:+.0f} ({r.L_S2026:+.0f} / {r.S_S2026:+.0f}) · {r.S2026_o:+.0f} · {(f'{r.S2026_c:+.0f} ({r.S2026_pct:.0f})' if c else '—')} | "
                 f"{fmt(r.DD)} / {fmt(r.DD_o)} / {(f'{fmt(r.DD_c)} ({r.DD_pct:.0f})' if c else '—')} | "
                 f"{fmt(r.DDe)} / {fmt(r.DDe_o)} / {(f'{fmt(r.DDe_c)} ({r.DDe_pct:.0f})' if c else '—')} | "
                 f"{r.K2e:.1f} / {r.K2e_o:.1f} / {(f'{r.K2e_c:.1f}' if c else '—')} % | {r.usd_y:+.0f} ({r.usd_rel:.0%}) | {r.PFmin:.2f} ({r.PFmin_o:.2f}) | "
                 f"{ok(r.m1)} {ok(r.m2)} {ok(r.m3)} {ok(r.m4)} | {ok(r.all4)} |")
    open(os.path.join(OUT, "w_table.md"), "w").write("\n".join(L) + "\n")
    print("\n".join(L), flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stage", choices=["lev3", "final"], required=True)
    a = ap.parse_args()
    stage_lev3() if a.stage == "lev3" else stage_final()


if __name__ == "__main__":
    main()
