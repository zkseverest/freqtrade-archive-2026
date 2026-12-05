"""
Grid 1h / 4h, часть 4 — факты без приёмки (бриф `agent/factory/briefs/Grid_1h4h_P4_2026-10.md` §2.1 шаг 1, §2.2 V0): разложение сделок носителей по бинам метрики
сигнального бара (колонки GRID_P4_COLS в trades.feather стенда `gs_stand.py`).
По узлу × метрике × бину × стороне: N, Σ, PF, PF по годам IS (2022–2025), доля стопов, медианы MFE / MAE в ATR и длительности, доля «закрытие вне области за 24 / 48 ч»
(вверх / вниз / по сделке / против сделки), бутстрэп-ДИ 90 % PF бина и разности PF «бин − остальные» (1000), контроль — перемешанная внутри года метрика (200 розыгрышей):
p95 размаха PF между бинами и p5 / p95 PF каждого бина. Метрики: va_w, vol_rel, vol_rel30, vol_conc, vol_ent, vol_slope, vol_tz, poc_drift (|…| и по стороне сделки — poc_drift_s),
vol_edge, g_w, и любые колонки trades.feather.
    python analytics/runs/grid_range/gs_bins.py --runs s_1a:0 s_1b:0 --metrics va_w --bins va_w=2,3,5,7 --out out/s_2/w1 --title "…"
    python analytics/runs/grid_range/gs_bins.py --runs s_1a:0 --metrics vol_rel,vol_conc --q 5 --out out/s_3/v0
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
BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2022, 2023, 2024, 2025]
P10 = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()


def pf(x: np.ndarray) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else (float("inf") if g > 0 else float("nan"))


def fmt(x: float, nd: int = 2) -> str:
    if x is None or not np.isfinite(x):
        return "∞" if x == float("inf") else "—"
    return f"{x:.{nd}f}"


def load(run: str, node: int, subset: str) -> pd.DataFrame:
    t = pd.read_feather(os.path.join(BASE, "out", run, "trades.feather"))
    t = t[(t["node"] == node) & t["year"].isin(YEARS)].copy()
    if subset == "10":
        t = t[t["pair"].isin(P10)]
    elif subset == "26":
        t = t[~t["pair"].isin(P10)]
    if "poc_drift" in t.columns:
        t["poc_drift_s"] = t["poc_drift"] * t["side"]
        t["poc_drift_abs"] = t["poc_drift"].abs()
    if "o_brk24" in t.columns:
        for h in (24, 48):
            t[f"brk{h}"] = (t[f"o_brk{h}"] != 0).astype(int)
            t[f"brk{h}_with"] = (t[f"o_brk{h}"] * t["side"] > 0).astype(int)
            t[f"brk{h}_against"] = (t[f"o_brk{h}"] * t["side"] < 0).astype(int)
    return t


def bin_edges(x: pd.Series, spec: str, q: int) -> List[float]:
    if spec:
        return [float(v) for v in spec.split(",")]
    v = x.dropna().values
    return [float(np.quantile(v, k / q)) for k in range(1, q)]


def assign(x: np.ndarray, edges: List[float]) -> np.ndarray:
    b = np.searchsorted(np.asarray(edges), x, side="right")
    return np.where(np.isfinite(x), b, -1)


def stats(t: pd.DataFrame) -> Dict:
    p = t["pnl"].values
    r = {"N": len(t), "S": float(p.sum()), "PF": pf(p), "stop": 100 * float((t["reason"] == "stop").mean()) if len(t) else np.nan,
         "mfe": float(t["mfe_atr"].median()) if "mfe_atr" in t.columns and len(t) else np.nan,
         "mae": float(t["mae_atr"].median()) if "mae_atr" in t.columns and len(t) else np.nan,
         "dur": float(t["dur_h"].median()) if len(t) else np.nan}
    for y in YEARS:
        r[f"PF{y}"] = pf(t.loc[t["year"] == y, "pnl"].values)
    for k in ("brk24", "brk48", "brk48_with", "brk48_against"):
        r[k] = 100 * float(t[k].mean()) if k in t.columns and len(t) else np.nan
    return r


def boot_pf(p: np.ndarray, rest: np.ndarray, rng: np.random.Generator, n: int = 1000) -> Dict:
    if len(p) < 10 or len(rest) < 10:
        return {"lo": np.nan, "hi": np.nan, "dlo": np.nan, "dhi": np.nan}
    a = np.array([pf(p[rng.integers(0, len(p), len(p))]) for _ in range(n)])
    b = np.array([pf(rest[rng.integers(0, len(rest), len(rest))]) for _ in range(n)])
    a, b = np.where(np.isfinite(a), a, np.nan), np.where(np.isfinite(b), b, np.nan)
    d = a - b
    return {"lo": float(np.nanpercentile(a, 5)), "hi": float(np.nanpercentile(a, 95)), "dlo": float(np.nanpercentile(d, 5)), "dhi": float(np.nanpercentile(d, 95))}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True, help="run:node[:подпись]")
    ap.add_argument("--metrics", required=True)
    ap.add_argument("--bins", nargs="*", default=[], help="метрика=границы через запятую (иначе квантили --q)")
    ap.add_argument("--q", type=int, default=5)
    ap.add_argument("--subset", default="36", choices=["36", "10", "26"])
    ap.add_argument("--shuffle", type=int, default=200)
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="")
    a = ap.parse_args()
    fixed = dict(x.split("=", 1) for x in a.bins)
    rng = np.random.default_rng(42)
    rows: List[Dict] = []
    L = [f"# {a.title or a.out}", "", f"Сделки IS 2022–2025, подмножество {a.subset} пар; бины — {'границы брифа' if fixed else f'квантили ({a.q})'} по сделкам узла. "
         "PF бина — сделки, чей сигнальный бар попал в бин. ДИ — бутстрэп 90 % (1000); «Δ к остальным» — ДИ разности PF бина и прочих сделок того же узла и стороны. "
         f"Контроль — метрика перемешана внутри года ({a.shuffle} розыгрышей): p95 размаха PF между бинами («размах факт / p95»).", ""]
    for spec in a.runs:
        parts = spec.split(":")
        run, node = parts[0], int(parts[1])
        tags_p = os.path.join(BASE, f"nodes_{run}_tags.json")
        label = parts[2] if len(parts) > 2 else (json.load(open(tags_p))[node] if os.path.exists(tags_p) else f"{run}#{node}")
        t = load(run, node, a.subset)
        L += [f"## {run}#{node} — {label}", ""]
        for m in a.metrics.split(","):
            if m not in t.columns:
                L += [f"(нет колонки {m})", ""]
                continue
            edges = bin_edges(t[m], fixed.get(m, ""), a.q)
            names = [f"< {fmt(edges[0])}"] + [f"{fmt(edges[i])}–{fmt(edges[i + 1])}" for i in range(len(edges) - 1)] + [f"≥ {fmt(edges[-1])}"]
            L += [f"### {m} (границы {', '.join(fmt(e) for e in edges)}; NaN метрики — {int(t[m].isna().sum())} сделок)", "",
                  "| сторона | бин | N | Σ | PF | ДИ 90 % | Δ к остальным (ДИ) | PF 22 / 23 / 24 / 25 | стопы % | MFE / MAE ATR | ч | вне области 24 / 48 ч % (по / против сделки 48 ч) | "
                  "PF перемеш. p5–p95 |",
                  "|---|---|---:|---:|---:|---|---|---|---:|---|---:|---|---|"]
            for sname, sv in (("обе", None), ("лонг", 1), ("шорт", -1)):
                ts = t if sv is None else t[t["side"] == sv]
                if len(ts) < 20:
                    continue
                x = ts[m].values.astype(float)
                yrs = ts["year"].values
                b = assign(x, edges)
                p = ts["pnl"].values
                nb = len(edges) + 1
                pf_real = np.array([pf(p[b == k]) for k in range(nb)])
                sh = np.zeros((a.shuffle, nb))
                for d in range(a.shuffle):
                    xs = x.copy()
                    for y in YEARS:
                        idx = np.flatnonzero(yrs == y)
                        xs[idx] = xs[idx][rng.permutation(len(idx))]
                    bs = assign(xs, edges)
                    sh[d] = [pf(p[bs == k]) for k in range(nb)]
                sh = np.where(np.isfinite(sh), sh, np.nan)
                fin = np.isfinite(pf_real)
                spread_real = float(np.nanmax(pf_real[fin]) - np.nanmin(pf_real[fin])) if fin.sum() >= 2 else np.nan
                spread_sh = np.nanmax(sh, axis=1) - np.nanmin(sh, axis=1)
                for k in range(nb):
                    tb = ts[b == k]
                    if len(tb) == 0:
                        continue
                    st = stats(tb)
                    bt = boot_pf(p[b == k], p[(b != k) & (b >= 0)], rng)
                    rows.append({"run": run, "node": node, "metric": m, "side": sname, "bin": names[k], **st, **bt,
                                 "sh_p5": float(np.nanpercentile(sh[:, k], 5)), "sh_p95": float(np.nanpercentile(sh[:, k], 95))})
                    L.append(f"| {sname} | {names[k]} | {st['N']} | {st['S']:+.0f} | {fmt(st['PF'])} | {fmt(bt['lo'])}–{fmt(bt['hi'])} | {fmt(bt['dlo'], 2)}…{fmt(bt['dhi'], 2)} | "
                             f"{fmt(st['PF2022'])} / {fmt(st['PF2023'])} / {fmt(st['PF2024'])} / {fmt(st['PF2025'])} | {fmt(st['stop'], 1)} | {fmt(st['mfe'])} / {fmt(st['mae'])} | "
                             f"{fmt(st['dur'], 0)} | {fmt(st['brk24'], 0)} / {fmt(st['brk48'], 0)} ({fmt(st['brk48_with'], 0)} / {fmt(st['brk48_against'], 0)}) | "
                             f"{fmt(np.nanpercentile(sh[:, k], 5))}–{fmt(np.nanpercentile(sh[:, k], 95))} |")
                L.append(f"| {sname} | **размах PF факт / p95 перемеш.** | | | {fmt(spread_real)} | {fmt(float(np.nanpercentile(spread_sh, 95)))} | | | | | | | |")
            L.append("")
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    pd.DataFrame(rows).to_csv(os.path.join(BASE, a.out + ".csv"), index=False)
    with open(os.path.join(BASE, a.out + ".md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"готово: {a.out}.md ({len(rows)} строк)")


if __name__ == "__main__":
    main()
