"""
Grid 1h / 4h, часть 1 (фабрика Grid_1h4h_P1, бриф §2.1 / §8): отчёт по прогонам стенда на 36 парах с разбиением на подмножества
10 пар части 0 / 26 новых / 36 — портфельные метрики узла по подмножеству (функции gt_report: PF по годам, maxDD, пик маржи по ногам, K2, издержки),
USDT/год на пару (Σ ÷ пар-лет с учётом молодых пар), доля пар в плюсе (полные пары — ≥ 3 лет из 4; молодые — все годы с данными),
2026 (январь — 13 октября) из отдельного прогона `--years 2026` того же файла узлов, таблица «пара × узел × год» и ρ Спирмена рангов пар между узлами.
    python analytics/runs/grid_range/gh_report.py --runs h_0r1@h_1y1 h_0r4@h_1y4 h_1_1a ... --out out/h_1/report [--pair-table] [--rho 0 1 ...]
  run = <тег out>[=<тег файла узлов>][@<тег прогона 2026>].
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List

import numpy as np
import pandas as pd

from analytics.runs.grid_range.gt_report import f2, max_dd, node_metrics, pf

BASE = "/home/dev/trade/analytics/runs/grid_range"
P10: List[str] = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
P26: List[str] = ("XMR BNB ATOM BCH DOT XLM BTC ADA QTUM LINK IOTA POL DASH HBAR FIL 1000SHIB SOL "
                  "ARPA TAO BAND SUSHI ENJ OP SUI AVAX UNI").split()
SUBSETS: Dict[str, List[str]] = {"10": P10, "26": P26, "36": P10 + P26}
YEARS = [2022, 2023, 2024, 2025]
FIRST_YEAR: Dict[str, int] = {"ARPA": 2023, "OP": 2023, "SUI": 2024, "TAO": 2025, "POL": 2025}   # = стенд (grid_stand_tf.FIRST_YEAR)
END_2026 = pd.Timestamp("2026-10-14", tz="UTC")              # 2026 — входы по 13.10.2026 включительно (бриф §2.1 В3)


def active_years(p: str) -> List[int]:
    """Годы IS с данными пары (первый год — FIRST_YEAR стенда)."""
    return [y for y in YEARS if y >= FIRST_YEAR.get(p, YEARS[0])]


def pair_years(pairs: List[str]) -> int:
    return sum(len(active_years(p)) for p in pairs)


def load_trades(tag: str) -> pd.DataFrame:
    t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
    t["open"] = pd.to_datetime(t["open"], utc=True)
    return t


def labels(tag: str, ntag: str) -> List[str]:
    tpath = os.path.join(BASE, f"nodes_{ntag}_tags.json")
    tags = json.load(open(tpath)) if os.path.exists(tpath) else []
    nn = len(pd.read_csv(os.path.join(BASE, "out", tag, "nodes.csv")))
    return [tags[k] if k < len(tags) else f"{tag}#{k}" for k in range(nn)]


def parse(spec: str):
    t26 = None
    if "@" in spec:
        spec, t26 = spec.split("@", 1)
    tag, ntag = spec.split("=", 1) if "=" in spec else (spec, spec)
    return tag, ntag, t26


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="Grid 1h / 4h, часть 1 — отчёт")
    ap.add_argument("--pair-table", action="store_true")
    ap.add_argument("--axis-ref", action="store_true", help="колонка правила оси: лет с PF выше опорного (узел 0 прогона) на 10 и на 26 парах; ✓✓ — ≥ 3 на обоих")
    ap.add_argument("--subsets", nargs="*", default=["10", "26", "36"], help="какие подмножества выводить в таблицу")
    ap.add_argument("--show-run", action="store_true", help="тег прогона перед меткой узла (фазы / прогоны с одинаковыми узлами)")
    ap.add_argument("--rho", nargs="*", default=None, help="метки-префиксы узлов для ρ Спирмена рангов пар (по USDT/год на 36 парах); пусто — все узлы")
    a = ap.parse_args()
    nodes: List[Dict] = []
    for spec in a.runs:
        tag, ntag, t26 = parse(spec)
        tr = load_trades(tag)
        ty = tr[tr["year"].isin(YEARS)]
        tr26 = None
        if t26:
            x = load_trades(t26)
            tr26 = x[(x["year"] == 2026) & (x["open"] < END_2026)]
        for k, lab in enumerate(labels(tag, ntag)):
            nodes.append({"run": tag, "node": k, "label": lab, "t": ty[ty["node"] == k],
                          "t26": tr26[tr26["node"] == k] if tr26 is not None else None})
    recs, prow = [], []
    for nd in nodes:
        for sname, pairs in SUBSETS.items():
            t = nd["t"][nd["t"]["pair"].isin(pairs)]
            m = node_metrics(t)
            m["per_pair_y"] = m["sum"] / pair_years(pairs)
            # доля пар в плюсе: полные (4 года) — ≥ 3 лет > 0; молодые — все годы с данными > 0
            full_ok = full_n = young_ok = young_n = 0
            for p in pairs:
                tp = t[t["pair"] == p]
                ay = active_years(p)
                pos = sum(tp[tp["year"] == y]["pnl"].sum() > 0 for y in ay)
                if len(ay) == 4:
                    full_n += 1
                    full_ok += int(pos >= 3)
                else:
                    young_n += 1
                    young_ok += int(pos == len(ay))
            m.update({"full_ok": full_ok, "full_n": full_n, "young_ok": young_ok, "young_n": young_n})
            if nd["t26"] is not None:
                t26 = nd["t26"][nd["t26"]["pair"].isin(pairs)]
                m.update({"S2026": float(t26["pnl"].sum()), "PF2026": pf(t26["pnl"]) if len(t26) else float("nan"), "N2026": int(len(t26))})
            else:
                m.update({"S2026": float("nan"), "PF2026": float("nan"), "N2026": 0})
            recs.append({"run": nd["run"], "node": nd["node"], "label": nd["label"], "subset": sname, **m})
        if a.pair_table:
            t = nd["t"]
            for p in SUBSETS["36"]:
                tp = t[t["pair"] == p]
                ay = active_years(p)
                sy = {y: float(tp[tp["year"] == y]["pnl"].sum()) for y in YEARS}
                pfy = {y: pf(tp[tp["year"] == y]["pnl"]) for y in YEARS}
                ny = {y: int((tp["year"] == y).sum()) for y in YEARS}
                close = tp["open"] + pd.to_timedelta(tp["dur_h"], unit="h")
                s26 = float(nd["t26"][nd["t26"]["pair"] == p]["pnl"].sum()) if nd["t26"] is not None else float("nan")
                prow.append({"run": nd["run"], "node": nd["node"], "label": nd["label"], "pair": p, "sub": "10" if p in P10 else "26",
                             "years_act": len(ay), "usdt_y": sum(sy.values()) / len(ay), "PFmin": min(pfy[y] for y in ay) if len(tp) else float("nan"),
                             "N_y": len(tp) / len(ay), "DD": max_dd(close, tp["pnl"]), "pos_years": sum(sy[y] > 0 for y in ay),
                             "stop": 100 * float((tp["reason"] == "stop").mean()) if len(tp) else float("nan"), "S2026": s26,
                             **{f"S{y}": sy[y] for y in YEARS}, **{f"PF{y}": pfy[y] for y in YEARS}, **{f"N{y}": ny[y] for y in YEARS}})
    R = pd.DataFrame(recs)
    if a.axis_ref:                                   # правило оси (бриф §2.2): PF выше опорного (узел 0 прогона) в ≥ 3 годах из 4 — по подмножеству
        beat = []
        for _, r in R.iterrows():
            b = R[(R["run"] == r["run"]) & (R["node"] == 0) & (R["subset"] == r["subset"])]
            beat.append(np.nan if r["node"] <= 0 or b.empty else int(sum(r[f"PF{y}"] > b.iloc[0][f"PF{y}"] for y in YEARS)))
        R["beat"] = beat
        ok = {}
        for (run, node), g in R.groupby(["run", "node"]):
            bb = g.set_index("subset")["beat"]
            ok[(run, node)] = bool(node > 0 and bb.get("10", 0) >= 3 and bb.get("26", 0) >= 3)
        R["axis_ok"] = [ok[(r["run"], r["node"])] for _, r in R.iterrows()]
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    R.to_csv(out + "_nodes.csv", index=False)
    L = [f"# {a.title}", "",
         "Пары: 10 части 0 (TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR) · 26 новых (" + " ".join(P26) + ") · 36 = 10 + 26. "
         "Молодые: ARPA, OP с 2023; SUI с 2024; TAO, POL с 2025 (годы портфеля — по парам, что есть).",
         "IS 2022–2025 · стенд slip 0.02 % × 2, комиссия 0.06 % × 2, фандинг · стейк 100 × плечо 3 на ногу. Гейт M: PF ≥ 1.2 каждый год и ≥ 1.5 в ≥ 3 из 4; "
         "класс A: PF ≥ 1.2 каждый год. K2 = пик маржи + 2 × maxDD. USDT/год на пару = Σ ÷ пар-лет. Пары в плюсе: полные — ≥ 3 лет из 4 / молодые — все годы с данными.",
         "2026 — прогон `--years 2026` (входы 01.01–13.10.2026), один взгляд.", "",
         "| узел | пары | PF 22 / 23 / 24 / 25 | мин / ср | гейт | USDT/год | на пару | N/год | maxDD | Σ / DD | пик маржи | доход на K2 % | стопы % | ч | издержки % | "
         "пары в плюсе (полн. / мол.) | 2026: Σ / PF / N |",
         "|---|---|---|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|"]
    for _, r in R.iterrows():
        if r["subset"] not in a.subsets:
            continue
        pfs = " / ".join(f2(r[f"PF{y}"]) for y in YEARS)
        gm = "✓" if r["gateM"] else ("A" if r["classA"] else "✗")
        if a.axis_ref and r["subset"] in ("10", "26") and np.isfinite(r.get("beat", np.nan)):
            gm += f" · ось {int(r['beat'])}/4" + (" ✓✓" if r["axis_ok"] and r["subset"] == "26" else "")
        s26 = f"{r['S2026']:+.0f} / {f2(r['PF2026'])} / {int(r['N2026'])}" if r["N2026"] > 0 else "—"
        yo = f" / {int(r['young_ok'])}–{int(r['young_n'])}" if r["young_n"] else ""
        L.append(f"| {(r['run'] + ' · ') if a.show_run else ''}{r['label'].split(' — ')[0]} | {r['subset']} | {pfs} | {f2(r['PFmin'])} / {f2(r['PFavg'])} | {gm} | {r['usdt_y']:+.0f} | {r['per_pair_y']:+.1f} | "
                 f"{r['N_y']:.0f} | {r['DD']:.0f} | {f2(r['S_DD'], 1)} | {f2(r['mrg_pk'], 0)} | {f2(r['ret_K2'], 1)} | {f2(r['stop'], 1)} | {f2(r['hours'], 0)} | "
                 f"{f2(r['cost_share'], 0)} | {int(r['full_ok'])}–{int(r['full_n'])}{yo} | {s26} |")
    if a.pair_table and prow:
        P = pd.DataFrame(prow)
        P.to_csv(out + "_pairs.csv", index=False)
        short = {lab: lab.split(" — ")[0] for lab in P["label"].unique()}
        labs = list(dict.fromkeys(P["label"]))
        piv = P.pivot_table(index="pair", columns="label", values="usdt_y", sort=False)[labs]
        L += ["", "#### USDT/год по паре (на активный год; строка — пара, столбец — узел; * — молодая пара)", "",
              "| пара | под. | " + " | ".join(short[x] for x in labs) + " |", "|---|---|" + "---:|" * len(labs)]
        for p in piv.index:
            star = "*" if p in FIRST_YEAR else ""
            L.append(f"| {p}{star} | {'10' if p in P10 else '26'} | " + " | ".join(f"{v:+.0f}" for v in piv.loc[p].values) + " |")
        # ρ Спирмена рангов пар между узлами (USDT/год на 36 парах)
        sel = labs if not a.rho else [x for x in labs if any(x.startswith(pre) for pre in a.rho)]
        if len(sel) >= 2:
            rk = piv[sel].rank()
            rho = rk.corr(method="pearson")
            L += ["", "#### ρ Спирмена рангов пар (USDT/год, 36 пар)", "", "| узел | " + " | ".join(short[x] for x in sel) + " |", "|---|" + "---:|" * len(sel)]
            for x in sel:
                L.append(f"| {short[x]} | " + " | ".join(f"{rho.loc[x, y]:+.2f}" for y in sel) + " |")
        L += ["", "#### Пара × узел × год (Σ 22 / 23 / 24 / 25, · — нет данных; мин. PF; N/год; DD; лет > 0 из активных; стопы %; 2026)", "",
              "| узел | пара | Σ 22 / 23 / 24 / 25 | мин. PF | N/год | DD | лет > 0 | стопы % | 2026 |", "|---|---|---|---:|---:|---:|---:|---:|---:|"]
        for _, r in P.iterrows():
            ay = active_years(r["pair"])
            ss = " / ".join((f"{r[f'S{y}']:+.0f}" if y in ay else "·") for y in YEARS)
            s26 = f"{r['S2026']:+.0f}" if np.isfinite(r["S2026"]) else "—"
            L.append(f"| {short[r['label']]} | {r['pair']} | {ss} | {f2(r['PFmin'])} | {r['N_y']:.1f} | {r['DD']:.0f} | {int(r['pos_years'])}/{int(r['years_act'])} | "
                     f"{f2(r['stop'], 0)} | {s26} |")
    open(out + ".md", "w").write("\n".join(L) + "\n")
    print("\n".join(L[:len(R) + 8]))
    print(f"\n→ {out}.md, {out}_nodes.csv" + (f", {out}_pairs.csv" if a.pair_table else ""))


if __name__ == "__main__":
    main()
