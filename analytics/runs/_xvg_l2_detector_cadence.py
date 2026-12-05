"""
XLM VolState — P9 для D60: детектор провального состояния в БОЕВОЙ каденции (запрос пользователя 2026-08-26).

Прежний D60 (`_xvg_l2_detector.py`) переобучал детектор раз в год (expanding по годам) — это не каденция live.
Здесь тот же детектор (XGBoost на разметке H-A `A_d30_pf`: «уже в провале» по 30-дневному окну сделок
лайт с42; две модели — 1 признак `vol_rank` (= метод D60) и композит всех признаков — контроль)
переобучается по расписанию:
  --cadence monthly | weekly   (weekly = 7 дней, как retrain основной модели 365/7)
  --window  expanding | 365    (365 = скользящее окно 365 дней, как окно обучения основной модели)
Для каждого периода [P, P+шаг): обучение только на размеченных барах с датой < P (и ≥ P−окно при rolling);
минимум по 50 примеров каждого класса, иначе период = NaN (гейт в стратегии не срабатывает).
Метки H-A причинны (окно из сделок, закрытых до бара) — purge не нужен.

Выход: analytics/runs/xlm_vg/l2_det/<tag>/{regime_bad_prob_<tag>.csv, regime_bad_prob_<tag>_volrank.csv,
metrics.csv, summary.txt}. Метрики по годам: AUC обеих моделей, доля баров p>0.6, число обучений, доля NaN-периодов.

Запуск: python3 analytics/runs/_xvg_l2_detector_cadence.py --cadence weekly --window 365 --tag A_d30_R365w
"""
from __future__ import annotations

import argparse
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
from _xvg_l2_detector import PARAMS, SCREEN, OUT  # noqa: E402

MIN_CLASS = 50


def fit_predict(Xtr: np.ndarray, ytr: np.ndarray, Xte: np.ndarray, seed: int) -> np.ndarray:
    """P(bad) на тесте; классы 0 = good, 1 = bad."""
    m = XGBClassifier(**PARAMS, random_state=seed)
    m.fit(Xtr, ytr)
    return m.predict_proba(Xte)[:, 1]


def period_starts(cadence: str, start: pd.Timestamp, end: pd.Timestamp) -> list[pd.Timestamp]:
    """Границы периодов переобучения."""
    if cadence == "monthly":
        return list(pd.date_range(start, end, freq="MS", tz="UTC"))
    return list(pd.date_range(start, end, freq="7D", tz="UTC"))


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--labeling", default="A_d30_pf")
    ap.add_argument("--cadence", choices=["monthly", "weekly"], required=True)
    ap.add_argument("--window", choices=["expanding", "365"], required=True)
    ap.add_argument("--start", default="2022-01-01", help="первый период предсказания")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--tag", required=True)
    args = ap.parse_args()
    out = OUT / args.tag
    out.mkdir(parents=True, exist_ok=True)

    bars = load_bars()
    F_full = build_features(bars)
    years_all = bars["date"].dt.year.to_numpy()
    m_rng = (years_all >= YEARS[0]) & (years_all <= YEARS[-1])
    F = F_full.loc[m_rng].reset_index(drop=True).ffill().bfill()
    dates = bars.loc[m_rng, "date"].reset_index(drop=True)
    years = years_all[m_rng]

    L = pd.read_csv(SCREEN / "labels.csv")
    assert len(L) == len(F), "labels.csv не совпадает с барами — перезапустить скрин"
    lab_col = args.labeling if args.labeling.startswith("base_") else f"s42_{args.labeling}"
    lab = L[lab_col].to_numpy(float)

    X = F.to_numpy(float)
    Xv = F[["vol_rank"]].to_numpy(float)
    prob = np.full(len(F), np.nan)
    prob_v = np.full(len(F), np.nan)

    start = pd.Timestamp(args.start, tz="UTC")
    end = dates.iloc[-1]
    starts = period_starts(args.cadence, start, end)
    n_fit, n_skip = 0, 0
    d_np = dates.dt.tz_convert(None).to_numpy()            # naive UTC datetime64 — сравнимо с numpy
    to64 = lambda t: t.tz_convert(None).to_datetime64()    # noqa: E731
    for i, p0 in enumerate(starts):
        p1 = starts[i + 1] if i + 1 < len(starts) else end + pd.Timedelta(hours=4)
        te = (d_np >= to64(p0)) & (d_np < to64(p1))
        tr = (d_np < to64(p0)) & np.isfinite(lab)
        if args.window == "365":
            tr &= d_np >= to64(p0 - pd.Timedelta(days=365))
        ytr = lab[tr].astype(int)
        if te.sum() == 0:
            continue
        if ytr.sum() < MIN_CLASS or (len(ytr) - ytr.sum()) < MIN_CLASS:
            n_skip += 1
            continue
        prob[te] = fit_predict(X[tr], ytr, X[te], args.seed)
        prob_v[te] = fit_predict(Xv[tr], ytr, Xv[te], args.seed)
        n_fit += 1

    rows = []
    for ty in YEARS:
        te = (years == ty) & np.isfinite(lab) & np.isfinite(prob)
        if te.sum() == 0:
            rows.append({"year": ty, "n_test": 0})
            continue
        yte = lab[te].astype(int)
        row = {"year": ty, "n_test": int(te.sum()), "bad_share": float(yte.mean()),
               "covered_share": float(np.isfinite(prob[years == ty]).mean()),
               "flag_0.6_composite": float((prob[years == ty] > 0.6).mean()),
               "flag_0.6_volrank": float((prob_v[years == ty] > 0.6).mean())}
        if 0 < yte.sum() < len(yte):
            row["auc_composite"] = roc_auc_score(yte, prob[te])
            row["auc_volrank_model"] = roc_auc_score(yte, prob_v[te])
        rows.append(row)
    M = pd.DataFrame(rows)
    M.to_csv(out / "metrics.csv", index=False)
    pd.DataFrame({"date": dates, "regime_bad_prob": prob}).to_csv(out / f"regime_bad_prob_{args.tag}.csv", index=False)
    pd.DataFrame({"date": dates, "regime_bad_prob": prob_v}).to_csv(out / f"regime_bad_prob_{args.tag}_volrank.csv", index=False)
    lines = [f"детектор {args.tag}: разметка {lab_col} · каденция {args.cadence} · окно {args.window} · старт {args.start} · "
             f"обучений {n_fit} · пропущено периодов (мало примеров) {n_skip}", M.round(3).to_string(index=False)]
    (out / "summary.txt").write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
