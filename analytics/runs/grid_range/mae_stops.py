"""
Grid-Range: ход против входа (MAE) по сделкам стенда и геометрия стопа — указание пользователя 13.10
(«смотри распределение выходов по стопам по уровням ATR или %; если можно подтянуть стоп ближе к входу — подтянуть»).

    bash runs/run_py.sh analytics/runs/grid_range/mae_stops.py --tag stops_g --node 0 --years 2022-2026

Читает out/<tag>/trades.feather (узел node); по 1h-свечам пары считает для каждой сделки максимальный ход против цены первого входа (MAE)
в % цены и в ATR14 сигнального бара и ход в пользу (MFE); печатает распределения по исходам и числу ног, долю выигрышей, которые «убил бы»
более близкий стоп (наивно, без пересчёта цепочки — точные деньги даёт прогон стенда), и расстояние стопа от средней цены полной решётки
(запас до ликвидации при плечах 3 / 5 / 10). Результат — out/<tag>/mae_<node>.md.
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics/runs/grid_range")
import grid_stand as gs  # noqa: E402

LIQ = {3: 100 / 3 - 0.5, 5: 100 / 5 - 0.5, 10: 100 / 10 - 0.5}   # расстояние до ликвидации, % от средней цены (изолированная маржа, поддерживающая ≈ 0.5 %)


def q(s: pd.Series, p: float) -> float:
    return float(s.quantile(p)) if len(s) else float("nan")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--tag", required=True)
    ap.add_argument("--node", type=int, default=0)
    ap.add_argument("--years", default="2022-2026")
    ap.add_argument("--data-dir", default=gs.DATA_DIR)
    ap.add_argument("--out-dir", default=gs.OUT_DIR)
    a = ap.parse_args()
    y0, y1 = (int(x) for x in a.years.split("-"))
    years = list(range(y0, y1 + 1))
    d = os.path.join(a.out_dir, a.tag)
    tr = pd.read_feather(os.path.join(d, "trades.feather"))
    tr = tr[tr["node"] == a.node].reset_index(drop=True)
    nodes = pd.read_csv(os.path.join(d, "nodes.csv"))
    nd = nodes[nodes["node"] == a.node].iloc[0]
    step, max_adds = float(nd["step"]), int(nd["max_adds"])
    rows = []
    for pair, g in tr.groupby("pair"):
        ctx = gs.build_ctx(pair, "2h", years, a.data_dir)
        h1, l1 = ctx["h1"], ctx["l1"]
        for r in g.itertuples(index=False):
            j0, jx = (int(r.i) + 1) * 2, int(r.jx)
            end = jx if r.reason == "stop" else max(j0, jx - 1)          # выход по средней/барьеру — по open бара jx, его low/high уже после выхода
            lo, hi = np.nanmin(l1[j0:end + 1]), np.nanmax(h1[j0:end + 1])
            if r.side == 1:
                mae, mfe = 100 * (r.p0 - lo) / r.p0, 100 * (hi - r.p0) / r.p0
            else:
                mae, mfe = 100 * (hi - r.p0) / r.p0, 100 * (r.p0 - lo) / r.p0
            rows.append({"pair": pair, "year": int(r.year), "side": int(r.side), "reason": str(r.reason), "legs": int(r.max_legs), "pnl": float(r.pnl),
                         "atr_pct": float(r.atr_pct), "mae_pct": float(max(mae, 0.0)), "mae_atr": float(max(mae, 0.0) / r.atr_pct), "mfe_pct": float(max(mfe, 0.0)),
                         "dur_h": int(r.dur_h), "stop_pct": float(100 * r.side * (r.p0 - r.stop) / r.p0)})
    df = pd.DataFrame(rows)
    df["win"] = df["pnl"] > 0
    L: List[str] = [f"# MAE и геометрия стопа · тег {a.tag}, узел {a.node} · {a.years} · сделок {len(df)} · Σ {df['pnl'].sum():+.0f}", "",
                    f"Узел: {', '.join(f'{k}={nd[k]}' for k in ('sl_mode', 'sl', 'step', 'max_adds', 'vol_min'))}. MAE — максимальный ход против цены первого входа до выхода "
                    "(для стопа — включая свечу стопа); в ATR — в ATR14 сигнального бара. Стоп в % — фактическое расстояние стопа узла от первого входа.", ""]
    # 1. по исходам
    L += ["## 1. По исходам", "", "| исход | N | доля | Σ USDT | средний P&L | MAE % p50 / p75 / p90 / p95 | MAE ATR p50 / p90 | MFE % p50 | часов p50 |", "|---|---:|---:|---:|---:|---|---|---:|---:|"]
    for reason, g in df.groupby("reason"):
        L.append(f"| {reason} | {len(g)} | {100 * len(g) / len(df):.0f} % | {g['pnl'].sum():+.0f} | {g['pnl'].mean():+.1f} | "
                 f"{q(g['mae_pct'], .5):.2f} / {q(g['mae_pct'], .75):.2f} / {q(g['mae_pct'], .9):.2f} / {q(g['mae_pct'], .95):.2f} | "
                 f"{q(g['mae_atr'], .5):.2f} / {q(g['mae_atr'], .9):.2f} | {q(g['mfe_pct'], .5):.2f} | {g['dur_h'].median():.0f} |")
    L.append(f"| **все** | {len(df)} | 100 % | {df['pnl'].sum():+.0f} | {df['pnl'].mean():+.1f} | "
             f"{q(df['mae_pct'], .5):.2f} / {q(df['mae_pct'], .75):.2f} / {q(df['mae_pct'], .9):.2f} / {q(df['mae_pct'], .95):.2f} | "
             f"{q(df['mae_atr'], .5):.2f} / {q(df['mae_atr'], .9):.2f} | {q(df['mfe_pct'], .5):.2f} | {df['dur_h'].median():.0f} |")
    # 2. по числу ног
    L += ["", "## 2. По числу ног (группы не пересекаются, Σ складываются в итог)", "",
          "| ног | N | доля | Σ USDT | PF | WR | стопов | средний выигрыш | средний проигрыш | MAE % p50 / p90 у выигрышей | MAE % p50 у стопов |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---:|"]
    for legs, g in df.groupby("legs"):
        w, lo_ = g[g["win"]], g[~g["win"]]
        pf = w["pnl"].sum() / -lo_["pnl"].sum() if len(lo_) and lo_["pnl"].sum() < 0 else float("inf")
        st = g[g["reason"] == "stop"]
        L.append(f"| {legs} | {len(g)} | {100 * len(g) / len(df):.0f} % | {g['pnl'].sum():+.0f} | {pf:.2f} | {100 * g['win'].mean():.0f} % | {100 * len(st) / len(g):.0f} % | "
                 f"{w['pnl'].mean():+.1f} | {lo_['pnl'].mean() if len(lo_) else 0:+.1f} | {q(w['mae_pct'], .5):.2f} / {q(w['mae_pct'], .9):.2f} | {q(st['mae_pct'], .5):.2f} |")
    # 3. наивная оценка более близких стопов
    L += ["", "## 3. Более близкий стоп — наивно по MAE (без пересчёта цепочки сделок; точные деньги — прогон стенда `stops_g`)", "",
          "| стоп | сделок с ходом против ≥ стопа | выигрышных сделок, которые стоп убил бы | Σ этих выигрышей | проигрышей с ходом ≥ стопа (их Σ) |", "|---|---:|---:|---:|---:|"]
    wins = df[df["win"]]
    loss = df[~df["win"]]
    for kind, vals in (("ATR", [1.0, 1.5, 2.0, 2.5, 3.0, 3.5]), ("%", [2.0, 3.0, 4.0, 5.0, 6.0, 8.0])):
        for s in vals:
            col = "mae_atr" if kind == "ATR" else "mae_pct"
            hit_all = (df[col] >= s).mean()
            hw = wins[wins[col] >= s]
            hl = loss[loss[col] >= s]
            L.append(f"| {s:g} {kind} | {100 * hit_all:.1f} % | {100 * len(hw) / max(len(wins), 1):.1f} % ({len(hw)}) | {hw['pnl'].sum():+.0f} | {100 * len(hl) / max(len(loss), 1):.0f} % ({hl['pnl'].sum():+.0f}) |")
    # 4. геометрия стопа и ликвидация
    full = df[df["legs"] == max_adds + 1]
    off = step * max_adds / 2.0                                      # средняя цена полной решётки ниже первого входа на step·(1+…+max_adds)/(max_adds+1) = step·max_adds/2
    dist = full["stop_pct"] - off
    L += ["", "## 4. Стоп в % и запас до ликвидации", "",
          f"Стоп узла от первого входа, % цены (все сделки): p10 {q(df['stop_pct'], .1):.1f} · p25 {q(df['stop_pct'], .25):.1f} · p50 {q(df['stop_pct'], .5):.1f} · "
          f"p75 {q(df['stop_pct'], .75):.1f} · p90 {q(df['stop_pct'], .9):.1f} · max {df['stop_pct'].max():.1f}; ATR % на входе p50 {q(df['atr_pct'], .5):.2f}.", "",
          f"Полная решётка ({max_adds + 1} ног, N {len(full)}): средняя цена ниже первого входа на {off:.3f} %; расстояние стопа от средней цены, %: "
          f"p50 {q(dist, .5):.1f} · p90 {q(dist, .9):.1f} · max {dist.max() if len(dist) else float('nan'):.1f}.", "",
          "| плечо | ликвидация от средней цены, % | сделок полной решётки со стопом дальше ликвидации | сделок полной решётки, у которых MAE дошла до ликвидации |", "|---|---:|---:|---:|"]
    for lev, liq in LIQ.items():
        far = (dist > liq).mean() if len(dist) else float("nan")
        hit = ((full["mae_pct"] - off) > liq).mean() if len(full) else float("nan")
        L.append(f"| {lev} | {liq:.1f} | {100 * far:.1f} % | {100 * hit:.1f} % |")
    text = "\n".join(L)
    print(text)
    out = os.path.join(d, f"mae_{a.node}.md")
    open(out, "w").write(text)
    df.to_csv(os.path.join(d, f"mae_{a.node}.csv"), index=False)
    print("\n→", out)


if __name__ == "__main__":
    main()
