#!/usr/bin/env python3
"""MACross-2H §27.19, этапы 1 + 3: предсказуемость осей состояния рынка (Пардо) из каузальных признаков
Feature Lab и отбор признаков по López de Prado (purged K-fold + embargo, MDA, кластерный MDA).

Для каждой цели (`pardo_state`: er / range / class_s на окне H):
  1. признаки всех OHLCV-групп Feature Lab (+ новая `regime_ext`), фильтр качества → дедуп corr > 0.95 →
     MI top-N (как в лаборатории);
  2. контроль утечки: |Спирмен| одного признака с целью на 2022–2025 > 0.4 помечается ⚠ (проверить руками);
  3. walk-forward по годам: обучение на всех барах ДО года Y минус purge H, тест на Y — Спирмен / AUC по годам;
  4. PurgedKFold(5, purge H, embargo H): MDA по признакам и по кластерам (ONC-lite), стабильность по фолдам;
  5. отбор: признаки с MDA > 0 в ≥ 3 фолдах из 5, ранг по MDA, не более 4 из одного кластера, всего ≤ K
     → JSON для детектора (этап 4).
Выход: <out>/<target>_{mda,yearly}.csv, <target>_clusters.json, <target>_selected.json, summary.txt.
Запуск на VPS-2 (docker, -w /home/dev/trade/analytics, PYTHONPATH=analytics:trade, MA_CROSS_PRIMARY=5/20/ema):
  python3 runs/_m2h_zec_state_ml.py --pair ZEC --horizon 36
"""
from __future__ import annotations

import argparse
import importlib
import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, "/home/dev/trade")
from feature_lab.core.selection import drop_correlated, drop_low_quality, mutual_info  # noqa: E402
from feature_lab.core.purged_cv import PurgedKFold, feature_clusters, mda, yearly_walkforward  # noqa: E402
from target_lab.targets import pardo_state  # noqa: E402

DATA = "/home/dev/trade/user-data-ai/data/binance/futures/{p}_USDT_USDT-2h-futures.feather"
GROUPS = ["momentum", "trend", "volatility", "volume", "returns", "regime", "regime_ext", "changepoint", "fracdiff",
          "speed", "swing_position", "sequence_patterns", "macd_extended", "divergence", "ichimoku", "time_features",
          "tsmom_slow", "interactions", "ma_geometry", "ma_geometry_ext", "ma_cross_context", "microstructure",
          "impulse", "levels"]
TARGETS = {"er": "reg", "range": "reg", "class_s": "clf"}


def build_features(df: pd.DataFrame, groups: list[str], log) -> pd.DataFrame:
    parts = []
    for g in groups:
        t0 = time.time()
        try:
            mod = importlib.import_module(f"feature_lab.features.{g}")
            raw = mod.build(df)
            raw = raw.loc[:, raw.notna().mean() > 0.0]
            raw.columns = [f"{mod.GROUP}__{c}" for c in raw.columns]
            raw = raw.replace([np.inf, -np.inf], np.nan).astype(float)
            parts.append(raw)
            log(f"  группа {g:18s}: {raw.shape[1]:3d} признаков, {time.time() - t0:5.1f} с")
        except Exception as e:  # noqa: BLE001
            log(f"  группа {g:18s}: ПРОПУЩЕНА ({type(e).__name__}: {str(e)[:80]})")
    return pd.concat(parts, axis=1)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pair", default="ZEC")
    ap.add_argument("--horizon", type=int, default=36)
    ap.add_argument("--start", default="2021-07-01")
    ap.add_argument("--mi-top", type=int, default=80)
    ap.add_argument("--k", type=int, default=20)
    ap.add_argument("--out", default="/home/dev/trade/analytics/runs/m2h/zec_state")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []

    def log(s: str) -> None:
        print(s, flush=True); lines.append(s)

    df = pd.read_feather(DATA.format(p=a.pair))
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df[(df["date"] >= "2020-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
    log(f"=== {a.pair} 2h, баров {len(df)}, окно H={a.horizon} ===")
    # группы Feature Lab ждут DatetimeIndex (time_features читает index.hour); выравнивание — по позиции
    X_all = build_features(df.set_index("date", drop=False), GROUPS, log)
    X_all.index = df.index
    log(f"признаков всего: {X_all.shape[1]}")
    years = df["date"].dt.year
    win = (df["date"] >= a.start).to_numpy()
    cv = PurgedKFold(n_splits=5, horizon=a.horizon, embargo=a.horizon)

    for tname, task in TARGETS.items():
        y = pardo_state.compute(df, horizon=a.horizon, mode=tname, er_thr=0.15)
        m = win & y.notna().to_numpy()
        X = X_all.loc[m]; yy = y.loc[m]; yr = years.loc[m]
        log(f"\n##### цель {tname} ({task}), баров {int(m.sum())}, доля/среднее цели {yy.mean():.3f}")
        X = drop_low_quality(X, max_nan_ratio=0.35)
        X, dropped = drop_correlated(X, threshold=0.95)
        log(f"после качества и дедупа corr>0.95: {X.shape[1]} признаков (снято {len(dropped)})")
        mi = mutual_info(X, yy)
        top = mi.head(a.mi_top).index.tolist()
        X = X[top]
        # утечка: одиночный Спирмен на 2022–2025
        m_is = yr.between(2022, 2025).to_numpy()
        rho = {c: spearmanr(X.loc[m_is, c], yy.loc[m_is], nan_policy="omit").correlation for c in X.columns}
        rho_s = pd.Series(rho)
        leaks = rho_s[rho_s.abs() > 0.4]
        if len(leaks):
            log("⚠ подозрение на утечку (|ρ| > 0.4): " + ", ".join(f"{k} {v:+.2f}" for k, v in leaks.items()))
        log(f"MI top-{a.mi_top}: первые 10 — " + ", ".join(f"{c.split('__', 1)[1]} {mi[c]:.3f}" for c in top[:10]))
        Xf = X.fillna(X.median())
        # walk-forward по годам
        wf = yearly_walkforward(Xf, yy, yr, task, a.horizon)
        wf.to_csv(out / f"{tname}_yearly.csv", index=False)
        log("walk-forward по годам (обучение до года, purge H): " + " · ".join(f"{int(r.year)}: {r.score:+.3f} (n_tr {int(r.n_train)})" for r in wf.itertuples()))
        # MDA по признакам и по кластерам
        tab, mean = mda(Xf, yy, task, cv, n_repeats=3)
        base = mean.attrs.get("base_scores", [])
        log("purged 5-fold: базовые скоры фолдов " + ", ".join(f"{b:+.3f}" for b in base))
        clusters = feature_clusters(Xf, max_k=20)
        ctab, cmean = mda(Xf, yy, task, cv, n_repeats=3, groups=clusters)
        pos_folds = (tab > 0).sum(axis=0)
        feat2cl = {f: c for c, fs in clusters.items() for f in fs}
        res = pd.DataFrame({"mda": mean, "folds_pos": pos_folds.reindex(mean.index), "mi": mi.reindex(mean.index),
                            "rho_single": rho_s.reindex(mean.index)})
        res["cluster"] = [feat2cl.get(f, "") for f in res.index]
        res["cluster_mda"] = [cmean.get(feat2cl.get(f, ""), np.nan) for f in res.index]
        res = res.sort_values(["cluster_mda", "mda"], ascending=False)
        res.to_csv(out / f"{tname}_mda.csv")
        json.dump(clusters, open(out / f"{tname}_clusters.json", "w"), ensure_ascii=False, indent=1)
        log(f"кластеров {len(clusters)}; кластерный MDA (топ-8): " + " · ".join(
            f"{c} {v:+.4f} [{len(clusters[c])}: {', '.join(f.split('__', 1)[1] for f in clusters[c][:3])}{'…' if len(clusters[c]) > 3 else ''}]"
            for c, v in cmean.head(8).items()))
        log("MDA по признакам (топ-15): " + " · ".join(f"{f.split('__', 1)[1]} {v:+.4f} ({int(pos_folds[f])}/5)" for f, v in mean.head(15).items()))
        # отбор: MDA>0 в ≥3 фолдах, ≤4 на кластер, ≤K
        sel, per_cl = [], {}
        for f in mean.index:
            if mean[f] <= 0 or pos_folds[f] < 3:
                continue
            c = feat2cl.get(f, "")
            if per_cl.get(c, 0) >= 4:
                continue
            sel.append(f); per_cl[c] = per_cl.get(c, 0) + 1
            if len(sel) >= a.k:
                break
        json.dump({"pair": a.pair, "horizon": a.horizon, "target": tname, "features": sel,
                   "yearly": wf.to_dict("records")}, open(out / f"{tname}_selected.json", "w"), ensure_ascii=False, indent=1)
        log(f"ОТОБРАНО {len(sel)}: " + ", ".join(f.split("__", 1)[1] for f in sel))
    (out / "summary.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
