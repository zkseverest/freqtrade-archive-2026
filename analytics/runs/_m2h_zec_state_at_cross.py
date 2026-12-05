#!/usr/bin/env python3
"""MACross-2H §27.19.2 — вопрос пользователя 14.09.2026: «анализируешь только кресты или все бары?»

Детектор состояния S обучался и оценивался на ВСЕХ барах, а применяется ТОЛЬКО на барах креста (вход
возможен лишь там). Здесь сравнение качества и разметки на двух множествах, без нового обучения:
  • доля S (ex-post: ER будущего окна < порога) среди всех баров и среди баров креста, по годам;
  • AUC детектора и Спирмен(p, ER будущего окна) на всех барах и только на крестах, по годам;
  • распределение p(S) на крестах против всех баров (медиана, доля выше порогов детектора);
  • исход креста (Σ ATR при барьере 36) по квинтилям p(S) на баре сигнала, по годам.
Запуск на VPS-2 (docker): python3 analytics/runs/_m2h_zec_state_at_cross.py --csv <detector>.csv
"""
from __future__ import annotations

import argparse
import sys

import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics")
from analytics.signals._ma_cross_core import atr as ma_atr, cross_dir  # noqa: E402
from target_lab.targets import pardo_state  # noqa: E402

FEATHER = "/home/dev/trade/user-data-ai/data/binance/futures/ZEC_USDT_USDT-2h-futures.feather"
YEARS = (2022, 2023, 2024, 2025, 2026)
H, SL, TP = 36, 3.0, 6.0


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--horizon", type=int, default=36)
    ap.add_argument("--er-thr", type=float, default=0.15)
    ap.add_argument("--thr", nargs="+", type=float, default=[0.552, 0.597, 0.656])
    a = ap.parse_args()
    df = pd.read_feather(FEATHER)
    df["date"] = pd.to_datetime(df["date"], utc=True).astype("datetime64[ns, UTC]")
    df = df[(df["date"] >= "2020-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
    det = pd.read_csv(a.csv); det["date"] = pd.to_datetime(det["date"], utc=True).astype("datetime64[ns, UTC]")
    p = df[["date"]].merge(det, on="date", how="left")["regime_bad_prob"].to_numpy(float)
    op, hi, lo, cl = (df[c].to_numpy(float) for c in ("open", "high", "low", "close"))
    atr = ma_atr(df).to_numpy(float)
    cd = cross_dir(df, 5, 20, "ema").to_numpy(float)
    yr = df["date"].dt.year.to_numpy()
    fwd_er = pardo_state.compute(df, horizon=a.horizon, mode="er").to_numpy(float)
    lab = np.where(np.isfinite(fwd_er), (fwd_er < a.er_thr).astype(float), np.nan)
    is_cross = cd != 0

    print("=== 1. доля S (ER будущего окна < %.2f): все бары против баров креста ===" % a.er_thr)
    for y in YEARS:
        m = (yr == y) & np.isfinite(lab)
        mc = m & is_cross
        print(f"  {y}: все бары {lab[m].mean():.3f} (N {int(m.sum())}) · кресты {lab[mc].mean():.3f} (N {int(mc.sum())}) · разница {lab[mc].mean() - lab[m].mean():+.3f}")

    print("\n=== 2. качество детектора: все бары против баров креста ===")
    for y in YEARS:
        m = (yr == y) & np.isfinite(lab) & np.isfinite(p)
        mc = m & is_cross
        if m.sum() < 100 or len(np.unique(lab[m])) < 2:
            continue
        auc_all = roc_auc_score(lab[m], p[m]); rho_all = spearmanr(p[m], fwd_er[m]).correlation
        if mc.sum() >= 30 and len(np.unique(lab[mc])) == 2:
            auc_c = roc_auc_score(lab[mc], p[mc]); rho_c = spearmanr(p[mc], fwd_er[mc]).correlation
            print(f"  {y}: AUC все {auc_all:.3f} / кресты {auc_c:.3f} · Спирмен все {rho_all:+.3f} / кресты {rho_c:+.3f} · крестов {int(mc.sum())}")
        else:
            print(f"  {y}: AUC все {auc_all:.3f} · крестов мало ({int(mc.sum())})")

    print("\n=== 3. распределение p(S): все бары против крестов (медиана и доля выше порогов) ===")
    for y in YEARS:
        m = (yr == y) & np.isfinite(p); mc = m & is_cross
        parts = " · ".join(f"p>{t:.3f}: все {np.mean(p[m] > t) * 100:.0f}% / кресты {np.mean(p[mc] > t) * 100:.0f}%" for t in a.thr)
        print(f"  {y}: медиана все {np.median(p[m]):.3f} / кресты {np.median(p[mc]):.3f} · {parts}")

    print("\n=== 4. исход креста (барьер 36, Σ ATR за вычетом 0.06) по квинтилям p(S) на баре сигнала ===")
    rows = []
    for t in range(len(df) - H - 1):
        d = cd[t]
        if d == 0.0 or not np.isfinite(atr[t]) or atr[t] <= 0 or yr[t] < 2022 or not np.isfinite(p[t]):
            continue
        entry = op[t + 1]; hh, ll = hi[t + 1:t + 1 + H], lo[t + 1:t + 1 + H]
        if d > 0:
            tp_h, sl_h = hh >= entry + TP * atr[t], ll <= entry - SL * atr[t]; end = (cl[t + H] - entry) / atr[t]
        else:
            tp_h, sl_h = ll <= entry - TP * atr[t], hh >= entry + SL * atr[t]; end = (entry - cl[t + H]) / atr[t]
        tp_i = int(np.argmax(tp_h)) if tp_h.any() else H + 1
        sl_i = int(np.argmax(sl_h)) if sl_h.any() else H + 1
        val = TP if tp_i < sl_i else (-SL if sl_i <= H else float(np.clip(end, -SL, TP)))
        rows.append({"year": int(yr[t]), "p": p[t], "val": val - 0.06, "tp": int(tp_i < sl_i)})
    E = pd.DataFrame(rows)
    E["q"] = pd.qcut(E["p"], 5, labels=[1, 2, 3, 4, 5])
    piv = E.pivot_table(index="year", columns="q", values="val", aggfunc=["sum", "count"], observed=False)
    print("  Σ ATR по квинтилям p(S) (1 = низкий p, 5 = высокий):")
    for y in YEARS:
        if y not in piv.index:
            continue
        print(f"  {y}: " + " · ".join(f"q{q} {piv.loc[y, ('sum', q)]:+6.1f}/{int(piv.loc[y, ('count', q)]):3d}" for q in (1, 2, 3, 4, 5)))
    g = E.groupby("q", observed=False).agg(Σ=("val", "sum"), N=("val", "size"), tp=("tp", "mean"))
    print("  все годы: " + " · ".join(f"q{q} Σ {r.Σ:+6.1f} N {int(r.N)} tp {r.tp * 100:4.1f}%" for q, r in g.iterrows()))


if __name__ == "__main__":
    main()
