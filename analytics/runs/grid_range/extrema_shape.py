"""
Grid-Range: как формируется экстремум вокруг входа G (вопрос пользователя 13.10 о разворотных паттернах и метке extrema для ML).

    bash runs/run_py.sh analytics/runs/grid_range/extrema_shape.py --tag stops_g --node 0 --years 2022-2026

По сделкам стенда (out/<tag>/trades.feather, узел node) и 1h-свечам: экстремум паттерна (минимум low за 3 бара ТФ до входа включительно — сетап и
подтверждение), экстремум после входа до выхода, на сколько ATR цена ушла за экстремум паттерна (0 — паттерн и был дном), через сколько часов после входа
наступил экстремум, сколько 1h-свечей цена провела в 0.25 ATR от него (V или плавное дно), сколько часов от экстремума до выхода; разбивка по исходу и по
глубине; квантили для выбора горизонта и порога метки. Результат — out/<tag>/extrema_<node>.md.
"""
from __future__ import annotations

import argparse
import os
import sys
from typing import List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics/runs/grid_range")
import grid_stand as gs  # noqa: E402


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
    rows = []
    for pair, g in tr.groupby("pair"):
        ctx = gs.build_ctx(pair, "2h", years, a.data_dir)
        h1, l1 = ctx["h1"], ctx["l1"]
        lo2, hi2, c2 = (ctx["tfdf"][k].values.astype(float) for k in ("low", "high", "close"))
        for r in g.itertuples(index=False):
            i, side = int(r.i), int(r.side)
            j0, jx = (i + 1) * 2, int(r.jx)
            end = jx if r.reason == "stop" else max(j0, jx - 1)
            a_abs = float(r.atr_pct) * float(r.p0) / 100.0
            pat_ext = np.nanmin(lo2[max(0, i - 2):i + 1]) if side == 1 else np.nanmax(hi2[max(0, i - 2):i + 1])
            seg = l1[j0:end + 1] if side == 1 else h1[j0:end + 1]
            if not np.isfinite(seg).any():
                continue
            k_ext = int(np.nanargmin(seg)) if side == 1 else int(np.nanargmax(seg))
            ext_after = float(seg[k_ext])
            beyond = side * (pat_ext - ext_after) / a_abs                       # > 0 — после входа цена ушла за экстремум паттерна (новый минимум)
            dwell = int(np.sum(np.abs(seg - ext_after) <= 0.25 * a_abs))        # 1h-свечей в 0.25 ATR от экстремума
            # сколько 2h-баров подряд после входа закрывались против позиции (ступени вниз) до экстремума
            rows.append({"pair": pair, "year": int(r.year), "side": side, "reason": str(r.reason), "legs": int(r.max_legs), "pnl": float(r.pnl),
                         "atr_pct": float(r.atr_pct), "mae_atr": side * (float(r.p0) - ext_after) / a_abs, "beyond_atr": beyond,
                         "t_ext_h": k_ext, "dwell_1h": dwell, "t_rec_h": (end - j0) - k_ext, "dur_h": int(r.dur_h),
                         "pat_vs_entry_atr": side * (float(r.p0) - pat_ext) / a_abs})
    df = pd.DataFrame(rows)
    df["win"] = df["pnl"] > 0
    L: List[str] = [f"# Форма экстремума вокруг входа · тег {a.tag}, узел {a.node} · {a.years} · сделок {len(df)}", "",
                    "beyond — на сколько ATR14 цена после входа ушла за экстремум паттерна (минимум low 3 баров ТФ до входа; ≤ 0 — паттерн и был дном); t_ext — часов от входа до экстремума; "
                    "dwell — 1h-свечей в 0.25 ATR от экстремума (1–2 — острое V, много — плоское дно); t_rec — часов от экстремума до выхода.", ""]
    # 1. где оказывается дно
    bins = [-np.inf, 0.0, 0.5, 1.5, 3.0, np.inf]
    names = ["паттерн = дно (≤ 0)", "ретест 0–0.5 ATR", "0.5–1.5 ATR ниже", "1.5–3 ATR ниже", "> 3 ATR ниже"]
    df["zone"] = pd.cut(df["beyond_atr"], bins, labels=names)
    L += ["## 1. Где оказывается экстремум относительно паттерна", "", "| зона | сделок | доля | WR | Σ USDT | PF | ног | t_ext p50, ч | dwell p50 | t_rec p50, ч |", "|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for z, g in df.groupby("zone", observed=True):
        w, lo_ = g[g["win"]], g[~g["win"]]
        pf = w["pnl"].sum() / -lo_["pnl"].sum() if len(lo_) and lo_["pnl"].sum() < 0 else float("inf")
        L.append(f"| {z} | {len(g)} | {100 * len(g) / len(df):.0f} % | {100 * g['win'].mean():.0f} % | {g['pnl'].sum():+.0f} | {pf:.2f} | {g['legs'].mean():.2f} | "
                 f"{g['t_ext_h'].median():.0f} | {g['dwell_1h'].median():.0f} | {g['t_rec_h'].median():.0f} |")
    # 2. форма по исходам
    L += ["", "## 2. Форма по исходам", "", "| исход | N | beyond p25 / p50 / p75 / p90 | t_ext p25 / p50 / p75, ч | dwell p50 / p75 | доля dwell ≤ 2 | t_rec p50, ч | паттерн ниже входа, ATR p50 |",
          "|---|---:|---|---|---|---:|---:|---:|"]
    for reason, g in df.groupby("reason"):
        L.append(f"| {reason} | {len(g)} | {q(g['beyond_atr'], .25):.2f} / {q(g['beyond_atr'], .5):.2f} / {q(g['beyond_atr'], .75):.2f} / {q(g['beyond_atr'], .9):.2f} | "
                 f"{q(g['t_ext_h'], .25):.0f} / {q(g['t_ext_h'], .5):.0f} / {q(g['t_ext_h'], .75):.0f} | {q(g['dwell_1h'], .5):.0f} / {q(g['dwell_1h'], .75):.0f} | "
                 f"{100 * (g['dwell_1h'] <= 2).mean():.0f} % | {q(g['t_rec_h'], .5):.0f} | {q(g['pat_vs_entry_atr'], .5):.2f} |")
    # 3. для метки: горизонты и пороги
    w = df[df["win"]]
    L += ["", "## 3. Для метки", "",
          f"Выигрыши: ход против входа (MAE, ATR) p50 / p75 / p80 / p90 = {q(w['mae_atr'], .5):.2f} / {q(w['mae_atr'], .75):.2f} / {q(w['mae_atr'], .8):.2f} / {q(w['mae_atr'], .9):.2f}; "
          f"часов до экстремума p50 / p80 / p90 = {q(w['t_ext_h'], .5):.0f} / {q(w['t_ext_h'], .8):.0f} / {q(w['t_ext_h'], .9):.0f}; длительность p50 / p80 / p90 = {q(w['dur_h'], .5):.0f} / {q(w['dur_h'], .8):.0f} / {q(w['dur_h'], .9):.0f}.",
          "", "| порог «дно близко»: beyond ≤ h ATR | доля сделок | WR внутри | Σ внутри | WR снаружи | Σ снаружи |", "|---|---:|---:|---:|---:|---:|"]
    for h in (0.0, 0.5, 1.0, 1.5, 2.0):
        inn, out = df[df["beyond_atr"] <= h], df[df["beyond_atr"] > h]
        L.append(f"| {h:.1f} | {100 * len(inn) / len(df):.0f} % | {100 * inn['win'].mean():.0f} % | {inn['pnl'].sum():+.0f} | {100 * out['win'].mean() if len(out) else float('nan'):.0f} % | {out['pnl'].sum():+.0f} |")
    L += ["", "| глубина MAE после входа, ATR | сделок | WR | Σ | ног |", "|---|---:|---:|---:|---:|"]
    for lo_b, hi_b in ((0, 0.5), (0.5, 1.0), (1.0, 1.5), (1.5, 2.5), (2.5, 3.5), (3.5, 99)):
        g = df[(df["mae_atr"] >= lo_b) & (df["mae_atr"] < hi_b)]
        if len(g):
            L.append(f"| {lo_b}–{hi_b if hi_b < 99 else '…'} | {len(g)} | {100 * g['win'].mean():.0f} % | {g['pnl'].sum():+.0f} | {g['legs'].mean():.2f} |")
    text = "\n".join(L)
    print(text)
    out = os.path.join(d, f"extrema_{a.node}.md")
    open(out, "w").write(text)
    df.to_csv(os.path.join(d, f"extrema_{a.node}.csv"), index=False)
    print("\n→", out)


if __name__ == "__main__":
    main()
