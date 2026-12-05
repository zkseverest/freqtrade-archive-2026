"""
Grid-Range m5 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §13.2–§13.4): таблица стенда (slip 0.02 %, 36 пар) по узлам m5 — как m3 / m4.

    bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m5_stand_table.py --tag m5_S [--tags-file out/m5/m5_S_nodes_tags.json] [--out m5_S_table]

По узлу: сд./год, PF 22–25, PF мин / ср, Σ IS, USDT/год, maxDD IS (дневной P&L по дню закрытия), пик маржи (интервалы ног legs_h, стейк ноги), K2 = пик маржи + 2 × DD,
доход %/год на K2, Σ / DD, 2026, гейт M (PF ≥ 1.2 каждый год IS и ≥ 1.5 в 3 из 4), причины выхода, перезаходы (N, Σ, PF, доля стопов, разложение «после кластера стопов
≥ 2 пар за 24 ч / одиночный»), плацебо (placebo_dd.csv: Σ / DD p95 и перцентиль). Правило «S / R лучше» (§13.2): доход на K2 выше опоры той же базы, Σ / DD не ниже,
выше p95 плацебо (если считалось), гейт M ✓, соседнее x (S-stop / S-exit) того же сглаживания тоже выше опоры (плато).
"""
from __future__ import annotations

import argparse
import json
import os
from typing import Dict, List

import numpy as np
import pandas as pd

OUT = "/home/dev/trade/analytics/runs/grid_range/out"
IS_YEARS = (2022, 2023, 2024, 2025)
T0, T1 = pd.Timestamp("2022-01-01", tz="UTC"), pd.Timestamp("2026-01-01", tz="UTC")


def pf(x: pd.Series) -> float:
    g, l_ = float(x[x > 0].sum()), float(-x[x < 0].sum())
    return g / l_ if l_ > 0 else (float("inf") if g > 0 else float("nan"))


def peak_margin(t: pd.DataFrame) -> float:
    """Пик занятой маржи по интервалам ног (часы от входа, стейк ноги) в окне IS."""
    ev_t, ev_m = [], []
    for o, lh in zip(t["open"], t["legs_h"]):
        if not isinstance(lh, str) or not lh:
            continue
        for leg in lh.split(";"):
            a, b, s = leg.split(":")
            ta, tb = o + pd.Timedelta(hours=int(a)), o + pd.Timedelta(hours=int(b))
            ev_t += [ta.value, tb.value]
            ev_m += [float(s), -float(s)]
    if not ev_t:
        return 0.0
    ev_t, ev_m = np.array(ev_t), np.array(ev_m)
    order = np.lexsort((ev_m, ev_t))                          # в один момент сначала освобождение
    cum = np.cumsum(ev_m[order])
    tt = ev_t[order]
    sel = (tt >= T0.value) & (tt < T1.value)
    return float(cum[sel].max()) if sel.any() else 0.0


def row(t: pd.DataFrame) -> Dict:
    ti = t[t["year"].isin(IS_YEARS)]
    close = t["open"] + pd.to_timedelta(t["dur_h"], unit="h")
    d = ti.groupby((ti["open"] + pd.to_timedelta(ti["dur_h"], unit="h")).dt.floor("D"))["pnl"].sum().sort_index().cumsum()
    dd = float((d.cummax().clip(lower=0) - d).max()) if len(d) else 0.0
    pfs = [pf(ti.loc[ti["year"] == y, "pnl"]) for y in IS_YEARS]
    s_is = float(ti["pnl"].sum())
    mpk = peak_margin(t) if "legs_h" in t.columns else float("nan")
    K = mpk + 2.0 * dd
    t26 = t[t["year"] == 2026]
    r = {"N_yr": len(ti) / 4, **{f"PF{y}": p for y, p in zip(IS_YEARS, pfs)}, "PFmin": float(np.nanmin(pfs)), "PFmean": float(np.nanmean(pfs)),
         "S_IS": s_is, "usd_yr": s_is / 4, "DD": dd, "mrg_pk": mpk, "K2": K, "roc": 100.0 * s_is / 4 / K if K > 0 else float("nan"),
         "S_DD": s_is / dd if dd > 0 else float("inf"), "S2026": float(t26["pnl"].sum()), "N2026": len(t26),
         "gateM": all(p >= 1.2 for p in pfs) and sum(p >= 1.5 for p in pfs) >= 3,
         "reasons": ", ".join(f"{k} {v}" for k, v in ti["reason"].value_counts().items()), "dur_med": float(ti["dur_h"].median()) if len(ti) else 0.0}
    if "re" in t.columns:
        re_ = ti[ti["re"] == 1]
        r.update({"re_N": len(re_), "re_S": float(re_["pnl"].sum()), "re_PF": pf(re_["pnl"]) if len(re_) else float("nan"),
                  "re_stop": float(re_["reason"].isin(("stop", "liq")).mean()) if len(re_) else float("nan")})
        r["_close"] = close
    return r


def cluster_split(t: pd.DataFrame) -> Dict:
    """Перезаходы по типу события-причины: выход предыдущей сделки пары — в момент, когда за 24 ч стопы / ликвидации у ≥ 2 пар (кластер), или одиночный."""
    t = t.sort_values(["pair", "open"]).copy()
    t["close"] = t["open"] + pd.to_timedelta(t["dur_h"], unit="h")
    stops = t[t["reason"].isin(("stop", "liq"))][["pair", "close"]].sort_values("close")
    st_t, st_p = stops["close"].values, stops["pair"].values
    out = {"cl": [], "one": []}
    for _, g in t.groupby("pair"):
        g = g.reset_index(drop=True)
        for k in range(1, len(g)):
            if g.at[k, "re"] != 1 or g.at[k, "year"] not in IS_YEARS:
                continue
            te = g.at[k - 1, "close"].to_datetime64()
            m = (st_t > te - np.timedelta64(24, "h")) & (st_t <= te)
            out["cl" if len(set(st_p[m])) >= 2 else "one"].append(float(g.at[k, "pnl"]))
    res = {}
    for k, v in out.items():
        s = pd.Series(v, dtype=float)
        res[k] = f"{len(s)} / {s.sum():+.0f} / PF {pf(s):.2f}" if len(s) else "0"
    return res


def fmt(x: float, nd: int = 2) -> str:
    return "∞" if np.isinf(x) else ("—" if np.isnan(x) else f"{x:.{nd}f}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--tags-file", default=None)
    ap.add_argument("--out", default=None)
    a = ap.parse_args()
    d = os.path.join(OUT, a.tag)
    tr = pd.read_feather(os.path.join(d, "trades.feather"))
    tr["open"] = pd.to_datetime(tr["open"], utc=True)
    tags = json.load(open(a.tags_file or os.path.join(OUT, "m5", f"{a.tag}_nodes_tags.json")))
    plc = {}
    pp = os.path.join(d, "placebo_dd.csv")
    if os.path.exists(pp):
        plc = {int(r["node"]): r for _, r in pd.read_csv(pp).iterrows()}
    rows = []
    for k, tg in enumerate(tags):
        t = tr[tr["node"] == k]
        if t.empty:
            continue
        r = row(t)
        r.pop("_close", None)
        r.update({"node": k, "base": tg.split("|")[0], "var": tg.split("|")[1]})
        if "re" in t.columns and r.get("re_N"):
            r.update({f"re_{kk}": v for kk, v in cluster_split(t).items()})
        if k in plc:
            r.update({"plc_p95": float(plc[k]["sd_p95"]), "plc_rank": float(plc[k]["sd_rank"])})
        rows.append(r)
        print(f"{tg}: Σ {r['S_IS']:+.0f} DD {r['DD']:.0f} K2 {r['K2']:.0f} доход {r['roc']:.1f} Σ/DD {r['S_DD']:.1f}", flush=True)
    df = pd.DataFrame(rows)
    # правило «лучше» и плато
    base = {r["base"]: r for r in rows if r["var"] == "base"}
    for r in rows:
        b = base.get(r["base"])
        if b is None or r["var"] == "base":
            r["better"] = ""
            continue
        ok = r["roc"] > b["roc"] and r["S_DD"] >= b["S_DD"] and r["gateM"]
        if "plc_p95" in r:
            ok = ok and r["S_DD"] > r["plc_p95"]
        r["vs_base"] = ok
    for r in rows:
        if r["var"] == "base" or not r.get("vs_base"):
            r["better"] = "" if r["var"] == "base" else "✗"
            continue
        v = r["var"]
        if v.startswith(("sstop_", "sexit_")):
            pre, sm, xs = v.split("_")
            grid = ["0.5", "1", "2"] if pre == "sstop" else ["0", "0.5"]
            x = xs[1:]
            nb = [g for g in grid if abs(grid.index(g) - grid.index(x)) == 1] if x in grid else []
            plateau = any(next((q.get("vs_base") for q in rows if q["base"] == r["base"] and q["var"] == f"{pre}_{sm}_x{n}"), False) for n in nb)
        else:
            plateau = True
        r["better"] = "✓" if plateau else "✓ (одиночная точка)"
    df = pd.DataFrame(rows)
    out = a.out or f"{a.tag}_table"
    os.makedirs(os.path.join(OUT, "m5"), exist_ok=True)
    df.to_csv(os.path.join(OUT, "m5", f"{out}.csv"), index=False)
    L = [f"# Grid m5 — стенд `{a.tag}` (slip 0.02 %, 36 пар; IS 2022–2025, 2026 — январь–сентябрь; доход — USDT/год ÷ K2, K2 = пик маржи + 2 × DD IS)", "",
         "| база | вариант | сд./год | PF 22 / 23 / 24 / 25 | PF мин / ср | Σ 22–25 | USDT/год | просадка | пик маржи | K2 | доход %/год | Σ / DD | 2026 Σ (N) | гейт M | "
         "перезаходов N / Σ / PF / стопов | после кластера / одиночные (N / Σ / PF) | плацебо Σ/DD p95 (перц.) | лучше опоры | причины выхода IS |",
         "|---|---|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---|---|---|---|---|---|---|"]
    for b in dict.fromkeys(r["base"] for r in rows):
        for r in sorted([q for q in rows if q["base"] == b], key=lambda q: -q["roc"]):
            re_c = (f"{r['re_N']} / {r['re_S']:+.0f} / {fmt(r['re_PF'])} / {100 * r['re_stop']:.0f} %" if r.get("re_N") else "—")
            cl = f"{r.get('re_cl', '—')} · {r.get('re_one', '—')}" if r.get("re_N") else "—"
            pl = f"{r['plc_p95']:.2f} ({100 * r['plc_rank']:.0f})" if "plc_p95" in r else "—"
            L.append(f"| {b} | {r['var']} | {r['N_yr']:.0f} | {' / '.join(fmt(r[f'PF{y}']) for y in IS_YEARS)} | {fmt(r['PFmin'])} / {fmt(r['PFmean'])} | "
                     f"{r['S_IS']:+.0f} | {r['usd_yr']:+.0f} | {r['DD']:.0f} | {r['mrg_pk']:.0f} | {r['K2']:.0f} | {fmt(r['roc'], 1)} | {fmt(r['S_DD'], 1)} | "
                     f"{r['S2026']:+.0f} ({r['N2026']}) | {'✓' if r['gateM'] else '✗'} | {re_c} | {cl} | {pl} | {r['better']} | {r['reasons']} |")
    md = "\n".join(L)
    open(os.path.join(OUT, "m5", f"{out}.md"), "w").write(md + "\n")
    print(md)
    print("M5_STAND_TABLE_OK")


if __name__ == "__main__":
    main()
