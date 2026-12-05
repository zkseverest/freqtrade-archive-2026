"""
XLM VolState — L2.4: обучаемый детектор провального состояния (бриф §4 L2.4, §5.A5/A8).

Вход: разметки `analytics/runs/xlm_vg/l2_screen/labels.csv` (колонки `s42_<A|B>_<k10|d30>_<pf|pnl>`),
ядра признаков `core_<разметка>.json` (после дедупа/VIF) — из `_xvg_l2_screen.py`; признаки считаются
заново теми же лаб-модулями (PRIMARY как в движке) + `vol_rank`.

Детектор: XGBoost-классификатор (метки строковые «bad»/«good» по правилу #35 — здесь sklearn-API с
целочисленной y и явным маппингом, в FreqAI детектор не живёт: его выход передаётся стратегии
внешней колонкой). Walk-forward по годам, expanding: обучение строго на годах < тестового
(2021–2022 → 2023, 2021–2023 → 2024, … → 2026). Для forward-разметок H-B последние `--purge` дней
обучающего диапазона выбрасываются (их метки заглядывают в тестовый год). Строки с NaN-меткой
не обучаются и не оцениваются.

Метрики по годам: AUC, precision/recall «провала» при p ∈ {0.5, 0.6, 0.7}, доля баров с p>порога;
плацебо ×`--placebo`: (а) перемешанные метки тестового года, (б) циркулярный сдвиг меток тестового
года — p95 AUC; контроль — однопризнаковый детектор `vol_rank` (та же модель на одном признаке)
и «сырой» `vol_rank` (AUC со знаком, выученным на обучающих годах).

Выход: analytics/runs/xlm_vg/l2_det/<tag>/{metrics.csv, regime_bad_prob_<tag>.csv (date, regime_bad_prob —
причинная колонка для стратегии; годы без детектора = NaN), summary.txt}.

Запуск: python3 analytics/runs/_xvg_l2_detector.py --labeling A_k10_pf --features core [--placebo 30]
"""
from __future__ import annotations

import argparse
import json
import sys
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
from sklearn.metrics import roc_auc_score
from xgboost import XGBClassifier

sys.path.insert(0, "/home/dev/trade/analytics/runs")
from _xvg_l2_screen import YEARS, build_features, load_bars  # noqa: E402

SCREEN = Path("/home/dev/trade/analytics/runs/xlm_vg/l2_screen")
OUT = Path("/home/dev/trade/analytics/runs/xlm_vg/l2_det")
THRESH = (0.5, 0.6, 0.7)
PARAMS = dict(n_estimators=300, learning_rate=0.03, max_depth=4, min_child_weight=20, subsample=0.8,
              colsample_bytree=0.8, reg_lambda=2.0, tree_method="hist", n_jobs=4, verbosity=0)


def fit_predict(Xtr: np.ndarray, ytr: np.ndarray, Xte: np.ndarray, seed: int) -> np.ndarray:
    """Классификатор провала; возвращает P(bad) на тесте. Классы: 0 = good, 1 = bad."""
    m = XGBClassifier(**PARAMS, random_state=seed)
    m.fit(Xtr, ytr)
    return m.predict_proba(Xte)[:, 1]


def prec_rec(y: np.ndarray, p: np.ndarray, thr: float) -> tuple[float, float, float]:
    """precision / recall провала и доля баров, помеченных детектором, при пороге thr."""
    flag = p > thr
    tp = float((flag & (y == 1)).sum())
    prec = tp / flag.sum() if flag.sum() else np.nan
    rec = tp / (y == 1).sum() if (y == 1).sum() else np.nan
    return prec, rec, float(flag.mean())


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--labeling", required=True, help="например A_k10_pf")
    ap.add_argument("--features", default="core", help="core | all | vol_rank | список через запятую")
    ap.add_argument("--placebo", type=int, default=30)
    ap.add_argument("--purge", type=int, default=30, help="дней обучающего хвоста, выбрасываемых для H-B")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--tag", default="")
    ap.add_argument("--from-year", type=int, default=YEARS[2],
                    help="первый тестовый год (по умолчанию 2023 = обучение ≥2 лет; 2022 = обучение только на 2021)")
    args = ap.parse_args()
    tag = args.tag or f"{args.labeling}_{args.features.replace(',', '+')[:40]}"
    out = OUT / tag
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(args.seed)

    bars = load_bars()
    F_full = build_features(bars)
    years_all = bars["date"].dt.year.to_numpy()
    m_rng = (years_all >= YEARS[0]) & (years_all <= YEARS[-1])
    F = F_full.loc[m_rng].reset_index(drop=True).ffill().bfill()
    dates = bars.loc[m_rng, "date"].reset_index(drop=True)
    years = years_all[m_rng]

    L = pd.read_csv(SCREEN / "labels.csv")
    assert len(L) == len(F), "labels.csv не совпадает с барами — перезапустить скрин"
    # разметка по сделкам лайт с42 (`A_d30_pf` → колонка s42_A_d30_pf) или по сделкам базы без ML
    # (`base_A_d30_pf` → колонка base_A_d30_pf; запрос пользователя 2026-08-26: детектор учится на провалах базы)
    lab_col = args.labeling if args.labeling.startswith("base_") else f"s42_{args.labeling}"
    lab = L[lab_col].to_numpy(float)

    if args.features == "core":
        feats = json.loads((SCREEN / f"core_{args.labeling}.json").read_text())["core"]
    elif args.features == "all":
        feats = [c for c in F.columns]
    elif args.features == "vol_rank":
        feats = ["vol_rank"]
    else:
        feats = args.features.split(",")
    if not feats:
        print("пустое ядро — детектор не обучается"); return
    X = F[feats].to_numpy(float)
    Xv = F[["vol_rank"]].to_numpy(float)
    is_forward = args.labeling.replace("base_", "").startswith("B_")

    prob = np.full(len(F), np.nan)
    prob_v = np.full(len(F), np.nan)
    rows = []
    for ty in [y for y in YEARS if y >= max(args.from_year, YEARS[1])]:   # по умолчанию 2023 … 2026; --from-year 2022 → +2022 (обучение на 2021)
        tr = (years < ty) & np.isfinite(lab)
        if is_forward and args.purge > 0:
            cutoff = pd.Timestamp(f"{ty}-01-01", tz="UTC") - pd.Timedelta(days=args.purge)
            tr &= (dates < cutoff).to_numpy()
        te = (years == ty) & np.isfinite(lab)
        ytr, yte = lab[tr].astype(int), lab[te].astype(int)
        if yte.sum() < 20 or (len(yte) - yte.sum()) < 20 or ytr.sum() < 50:
            rows.append({"year": ty, "n_train": int(tr.sum()), "n_test": int(te.sum()), "bad_share": float(yte.mean()) if len(yte) else np.nan,
                         "auc": np.nan, "note": "мало примеров класса"})
            continue
        p = fit_predict(X[tr], ytr, X[te], args.seed)
        pv = fit_predict(Xv[tr], ytr, Xv[te], args.seed)
        prob[te] = p
        prob_v[te] = pv
        auc = roc_auc_score(yte, p)
        auc_v = roc_auc_score(yte, pv)
        # сырой vol_rank: знак по обучающим годам
        raw_tr = roc_auc_score(ytr, Xv[tr, 0])
        raw = roc_auc_score(yte, Xv[te, 0])
        raw_signed = raw if raw_tr >= 0.5 else 1 - raw
        # плацебо: перемешивание и циркулярный сдвиг меток тестового года
        sh, cs = [], []
        for _ in range(args.placebo):
            sh.append(roc_auc_score(rng.permutation(yte), p))
            k = int(rng.integers(1, len(yte) - 1))
            cs.append(roc_auc_score(np.roll(yte, k), p))
        row = {"year": ty, "n_train": int(tr.sum()), "n_test": int(te.sum()), "bad_share": float(yte.mean()),
               "auc": auc, "auc_volrank_model": auc_v, "auc_volrank_raw_signed": raw_signed,
               "placebo_shuffle_p95": float(np.percentile(sh, 95)), "placebo_shift_p95": float(np.percentile(cs, 95)),
               "beats_shuffle": int(auc > np.percentile(sh, 95)), "beats_shift": int(auc > np.percentile(cs, 95)),
               "beats_volrank_model": int(auc > auc_v)}
        for thr in THRESH:
            pr, rc, fl = prec_rec(yte, p, thr)
            row[f"prec_{thr}"] = pr
            row[f"rec_{thr}"] = rc
            row[f"flag_{thr}"] = fl
        rows.append(row)
    M = pd.DataFrame(rows)
    M.to_csv(out / "metrics.csv", index=False)
    pd.DataFrame({"date": dates, "regime_bad_prob": prob}).to_csv(out / f"regime_bad_prob_{tag}.csv", index=False)
    pd.DataFrame({"date": dates, "regime_bad_prob": prob_v}).to_csv(out / f"regime_bad_prob_{tag}_volrank.csv", index=False)
    lines = [f"детектор {tag}: разметка {args.labeling} · признаков {len(feats)} · purge {args.purge if is_forward else 0} д · плацебо {args.placebo}",
             "признаки: " + ", ".join(feats), M.round(3).to_string(index=False)]
    ok_years = [int(r.year) for r in M.itertuples() if pd.notna(r.auc) and r.beats_shift == 1 and r.year in (2023, 2024, 2025)]
    lines.append(f"IS-годы с AUC выше плацебо (сдвиг) p95: {ok_years} → {len(ok_years)}/3 (гейт §5.A5: ≥2)")
    (out / "summary.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
