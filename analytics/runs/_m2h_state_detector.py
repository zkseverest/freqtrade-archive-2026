#!/usr/bin/env python3
"""MACross-2H §27.19, этап 4: детектор состояния «боковик» (S) по конвейеру EmV.

Разметка: S(t) = 1, если efficiency ratio БУДУЩЕГО окна t+1..t+H ниже `er_thr` (0.15 — априорный порог,
медиана ZEC 2h H=36 за 2021–2026); признаки — отобранные этапом 3 (`<target>_selected.json`, все каузальны).
Обучение: XGBClassifier с параметрами детектора EmV (`_xvg_l2_detector.PARAMS`), накопительное окно,
переобучение 1-го числа каждого месяца; **purge**: в обучение входят только бары, чьё окно метки закрыто
до границы месяца (t + H < p0). Предсказание — бары текущего месяца. Выход — CSV (date, regime_bad_prob)
в формате `macross.regime.file` (загрузчик `vol_state.load_regime`, движок без правок).

Оси конструкции (`--train-on`, `--calib`, `--horizon`), закрытые по решению пользователя 14.09.2026 «доделай до конца»:
  • `--train-on all|cross` — обучать на всех барах (как этап 4) или только на барах креста (≈ 260/год);
  • `--calib all|cross` — калибровать порог по доле флагов среди ВСЕХ баров (как этап 4) или среди КРЕСТОВ.
    §27.19.3: одна и та же p на крестах даёт в 1.5–3 раза меньше флагов, поэтому калибровка «по всем барам»
    давала гейт слабее заказанного (в 2026 — 1 % крестов вместо 10 %);
  • `--horizon` — окно состояния (36 = барьер сделки, 72 — контроль).

Дополнительно:
  • AUC и Спирмен(p, fwd_er) по годам; доля флагов по годам при порогах 0.30…0.80; три порога под
    доли ≈ 15 / 25 / 35 % на 2022–2025 (правило пула: гейт осмыслен при 13–32 % флагов);
  • интерпретируемое дерево глубины ≤ 3 (правила «избегать»): обучение на 2022–2025, листья с долей S
    выше базы на ≥ 10 п.п. в ≥ 3 годах из 4 = кандидаты (антифит §26.3.1); дерево «без года Y» ×4;
  • плацебо: случайные флаги с той же долей по годам (3 сида) при каждом пороге, CSV с p ∈ {0, 1}. ВАЖНО
    (исправление 14.09.2026): флаги ставятся ТОЛЬКО на бары креста и в количестве, равном числу крестов,
    флагованных детектором в этом году — иначе плацебо снимает больше сделок, чем детектор (в z12/z13 доля
    выравнивалась по всем барам: плацебо ≈ 25 % крестов против 13–22 % у детектора);
  • объединение с EmV: CSV с p = 1, если p_state > порог ИЛИ p_EmV > 0.40 (для точек с EmV; gate_p 0.5).
Запуск на VPS-2 (docker, -w /home/dev/trade/analytics, PYTHONPATH=analytics:trade, MA_CROSS_PRIMARY=5/20/ema,
монтировать configs → /home/dev/trade/user-data-ai/configs):
  python3 runs/_m2h_state_detector.py --pair ZEC --horizon 36 --target class_s
"""
from __future__ import annotations

import argparse
import importlib
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from sklearn.metrics import roc_auc_score
from sklearn.tree import DecisionTreeClassifier, export_text
from xgboost import XGBClassifier

sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, "/home/dev/trade")
from analytics.signals._ma_cross_core import cross_dir  # noqa: E402
from target_lab.targets import pardo_state  # noqa: E402

DATA = "/home/dev/trade/user-data-ai/data/binance/futures/{p}_USDT_USDT-2h-futures.feather"
EMV_CSV = "/home/dev/trade/user-data-ai/configs/regime2h/{p}_2h_A_d30_Em_volrank.csv"
PARAMS = dict(n_estimators=300, learning_rate=0.03, max_depth=4, min_child_weight=20, subsample=0.8,
              colsample_bytree=0.8, reg_lambda=2.0, tree_method="hist", n_jobs=4, verbosity=0)
YEARS = (2022, 2023, 2024, 2025, 2026)
IS = (2022, 2023, 2024, 2025)
MIN_CLASS = 200


def build_selected(df: pd.DataFrame, feats: list[str]) -> pd.DataFrame:
    """Строит только группы, нужные для отобранных признаков."""
    from _m2h_zec_state_ml import GROUPS   # список модулей драйвера; префикс колонки = mod.GROUP ≠ имя модуля
    prefixes = {f.split("__", 1)[0] for f in feats}
    parts = []
    for g in GROUPS:
        mod = importlib.import_module(f"feature_lab.features.{g}")
        if mod.GROUP not in prefixes:
            continue
        raw = mod.build(df)
        raw.columns = [f"{mod.GROUP}__{c}" for c in raw.columns]
        parts.append(raw)
    X = pd.concat(parts, axis=1)
    X.index = range(len(X))                       # выравнивание по позиции (группы ждут DatetimeIndex)
    missing = [f for f in feats if f not in X.columns]
    if missing:
        raise KeyError(f"нет признаков: {missing}")
    return X[feats].replace([np.inf, -np.inf], np.nan).astype(float)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pair", default="ZEC")
    ap.add_argument("--horizon", type=int, default=36)
    ap.add_argument("--target", default="class_s")
    ap.add_argument("--er-thr", type=float, default=0.15)
    ap.add_argument("--selected", default=None)
    ap.add_argument("--start", default="2022-01-01")
    ap.add_argument("--train-from", default="2021-07-01")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--shares", default="0.15,0.25,0.35")
    ap.add_argument("--train-on", choices=("all", "cross"), default="all")
    ap.add_argument("--calib", choices=("all", "cross"), default="all")
    ap.add_argument("--tag", default="", help="суффикс имени CSV (чтобы варианты не перетирали друг друга)")
    ap.add_argument("--min-class", type=int, default=MIN_CLASS)
    ap.add_argument("--placebo", type=int, default=3)
    ap.add_argument("--cross", default="5/20/ema", help="крест пары short/long/kind — для калибровки по крестам и плацебо")
    ap.add_argument("--selected-dir", default="/home/dev/trade/analytics/runs/m2h/zec_state",
                    help="каталог драйвера этапов 1+3 с <target>_selected.json (для других пар — свой)")
    ap.add_argument("--out", default="/home/dev/trade/analytics/runs/m2h/zec_state/detector")
    a = ap.parse_args()
    out = Path(a.out); out.mkdir(parents=True, exist_ok=True)
    sel_path = a.selected or f"{a.selected_dir}/{a.target}_selected.json"
    cs, cl, ck = a.cross.split("/"); cs, cl = int(cs), int(cl)
    feats = json.load(open(sel_path))["features"]
    lines: list[str] = []

    def log(s: str) -> None:
        print(s, flush=True); lines.append(s)

    df = pd.read_feather(DATA.format(p=a.pair))
    df["date"] = pd.to_datetime(df["date"], utc=True).astype("datetime64[ns, UTC]")
    df = df[(df["date"] >= "2020-06-01") & (df["date"] < "2026-09-01")].reset_index(drop=True)
    X = build_selected(df.set_index("date", drop=False), feats)
    fwd_er = pardo_state.compute(df, horizon=a.horizon, mode="er").to_numpy(float)
    lab = np.where(np.isfinite(fwd_er), (fwd_er < a.er_thr).astype(float), np.nan)
    dates = df["date"]; yr = dates.dt.year.to_numpy()
    is_cross = (cross_dir(df, cs, cl, ck).to_numpy(float) != 0)
    log(f"=== детектор S: {a.pair} 2h, H={a.horizon}, ER < {a.er_thr}, признаков {len(feats)}, "
        f"обучение на {'крестах' if a.train_on == 'cross' else 'всех барах'}, калибровка по "
        f"{'крестам' if a.calib == 'cross' else 'всем барам'} ===")
    log("признаки: " + ", ".join(f.split("__", 1)[1] for f in feats))
    log("доля S по годам: " + " · ".join(f"{y}: {np.nanmean(lab[yr == y]):.3f}" for y in YEARS))

    # ── walk-forward помесячно, expanding, purge H ──
    Xv = X.to_numpy(float)
    prob = np.full(len(df), np.nan)
    bar = pd.Timedelta(hours=2)
    starts = list(pd.date_range(pd.Timestamp(a.start, tz="UTC"), dates.iloc[-1], freq="MS"))
    tr_from = pd.Timestamp(a.train_from, tz="UTC")
    n_fit = 0
    for i, p0 in enumerate(starts):
        p1 = starts[i + 1] if i + 1 < len(starts) else dates.iloc[-1] + bar
        te = ((dates >= p0) & (dates < p1)).to_numpy()
        tr = ((dates >= tr_from) & (dates + bar * (a.horizon + 1) < p0)).to_numpy() & np.isfinite(lab)
        if a.train_on == "cross":
            tr = tr & is_cross                     # обучение только на барах креста (≈ 260/год)
        y = lab[tr]
        if te.sum() == 0 or y.sum() < a.min_class or (len(y) - y.sum()) < a.min_class:
            continue
        m = XGBClassifier(**PARAMS, random_state=a.seed).fit(Xv[tr], y.astype(int))
        prob[te] = m.predict_proba(Xv[te])[:, 1]
        n_fit += 1
    log(f"обучений {n_fit}, предсказано баров {int(np.isfinite(prob).sum())}")
    csv = pd.DataFrame({"date": dates, "regime_bad_prob": prob})
    keep = (dates >= "2021-01-01").to_numpy()
    csv = csv[keep]
    cross_csv = is_cross[keep]                      # маска крестов в границах CSV
    stem = f"{a.pair}_2h_S{a.horizon}_k{len(feats)}" + (f"_{a.tag}" if a.tag else "")
    csv.to_csv(out / f"{stem}.csv", index=False)

    # ── качество по годам ──
    for y in YEARS:
        m = (yr == y) & np.isfinite(prob) & np.isfinite(lab)
        if m.sum() < 100 or len(np.unique(lab[m])) < 2:
            log(f"{y}: нет предсказаний"); continue
        auc = roc_auc_score(lab[m], prob[m]); rho = spearmanr(prob[m], fwd_er[m]).correlation
        log(f"{y}: AUC {auc:.3f} · Спирмен(p, fwd ER) {rho:+.3f} · N {int(m.sum())} · доля S {lab[m].mean():.3f} · p̄ {prob[m].mean():.3f}")
    thr_grid = np.round(np.arange(0.30, 0.81, 0.05), 2)
    log("доля флагов (все бары) по годам при порогах: " + " | ".join(
        f"p>{t:.2f}: " + "/".join(f"{np.mean(prob[(yr == y) & np.isfinite(prob)] > t) * 100:.0f}" for y in YEARS) for t in thr_grid))
    log("доля флагов (кресты) по годам при порогах:   " + " | ".join(
        f"p>{t:.2f}: " + "/".join(f"{np.mean(prob[(yr == y) & np.isfinite(prob) & is_cross] > t) * 100:.0f}" for y in YEARS) for t in thr_grid))
    m_is = np.isin(yr, IS) & np.isfinite(prob)
    if a.calib == "cross":
        m_is = m_is & is_cross                      # §27.19.3: порог под долю флагов СРЕДИ КРЕСТОВ
    shares = [float(s) for s in a.shares.split(",")]
    thr_sel = [float(np.quantile(prob[m_is], 1 - s)) for s in shares]
    log(f"пороги под доли {'среди крестов' if a.calib == 'cross' else 'среди всех баров'}: "
        + ", ".join(f"{s:.0%} → p>{t:.3f}" for s, t in zip(shares, thr_sel)))
    for s, t in zip(shares, thr_sel):
        fa = [np.mean(prob[(yr == y) & np.isfinite(prob)] > t) * 100 for y in YEARS]
        fc = [np.mean(prob[(yr == y) & np.isfinite(prob) & is_cross] > t) * 100 for y in YEARS]
        log(f"  порог {s:.0%} (p>{t:.3f}): все бары " + "/".join(f"{v:.0f}" for v in fa)
            + " · кресты " + "/".join(f"{v:.0f}" for v in fc))

    # ── дерево-правила ──
    Xf = X.fillna(X.median())
    m_tr = np.isin(yr, IS) & np.isfinite(lab)
    names = [f.split("__", 1)[1] for f in feats]
    tree = DecisionTreeClassifier(max_depth=3, min_samples_leaf=400, random_state=a.seed).fit(Xf.to_numpy()[m_tr], lab[m_tr].astype(int))
    log("\nдерево глубины 3 (2022–2025, лист ≥ 400 баров):\n" + export_text(tree, feature_names=names, decimals=3))
    leaf = tree.apply(Xf.to_numpy())
    base = {y: float(np.nanmean(lab[(yr == y) & np.isfinite(lab)])) for y in YEARS}
    rows = []
    for lf in np.unique(leaf[m_tr]):
        r = {"лист": int(lf), "N IS": int(((leaf == lf) & m_tr).sum())}
        hits = 0
        for y in YEARS:
            mm = (leaf == lf) & (yr == y) & np.isfinite(lab)
            r[str(y)] = f"{np.mean(lab[mm]):.2f}/{int(mm.sum())}" if mm.sum() >= 50 else "—"
            if y in IS and mm.sum() >= 50 and np.mean(lab[mm]) >= base[y] + 0.10:
                hits += 1
        r["лет с S ≥ база+10пп"] = hits
        rows.append(r)
    log("листья: доля S / N по годам (база: " + ", ".join(f"{y} {base[y]:.2f}" for y in YEARS) + ")\n" + pd.DataFrame(rows).to_string(index=False))
    for Y in IS:
        mm = np.isin(yr, [y for y in IS if y != Y]) & np.isfinite(lab)
        t2 = DecisionTreeClassifier(max_depth=3, min_samples_leaf=400, random_state=a.seed).fit(Xf.to_numpy()[mm], lab[mm].astype(int))
        mt = (yr == Y) & np.isfinite(lab)
        auc = roc_auc_score(lab[mt], t2.predict_proba(Xf.to_numpy()[mt])[:, 1])
        root = names[t2.tree_.feature[0]] if t2.tree_.feature[0] >= 0 else "—"
        log(f"дерево без {Y}: AUC на {Y} {auc:.3f}, корень {root} ≤ {t2.tree_.threshold[0]:.3f}")

    # ── плацебо и объединение с EmV ──
    rng = np.random.default_rng(a.seed)
    emv_path = Path(EMV_CSV.format(p=a.pair))
    emv = None
    if emv_path.exists() and a.placebo > 0:
        e = pd.read_csv(emv_path); e["date"] = pd.to_datetime(e["date"], utc=True).astype("datetime64[ns, UTC]")
        emv = csv[["date"]].merge(e, on="date", how="left")["regime_bad_prob"].to_numpy(float)
    p = csv["regime_bad_prob"].to_numpy(float); cy = csv["date"].dt.year.to_numpy()
    made = []
    for s, t in zip(shares, thr_sel):
        tag = f"thr{int(round(t * 1000)):03d}"
        flag = np.where(np.isfinite(p), (p > t).astype(float), np.nan)
        pd.DataFrame({"date": csv["date"], "regime_bad_prob": flag}).to_csv(out / f"{stem}_{tag}.csv", index=False); made.append(f"{stem}_{tag}.csv")
        if emv is not None:
            both = np.where(np.isfinite(flag) | np.isfinite(emv), ((flag == 1) | (emv > 0.40)).astype(float), np.nan)
            pd.DataFrame({"date": csv["date"], "regime_bad_prob": both}).to_csv(out / f"{stem}_{tag}_emv.csv", index=False); made.append(f"{stem}_{tag}_emv.csv")
        for k in range(1, a.placebo + 1):
            # флаги ТОЛЬКО на крестах, ровно столько крестов, сколько флагует детектор в этом году
            pl = np.where(np.isfinite(flag), 0.0, np.nan)
            for y in np.unique(cy):
                mm = (cy == y) & np.isfinite(flag) & cross_csv
                if mm.sum() == 0:
                    continue
                n_flag = int(np.nansum(flag[mm])); idx = np.flatnonzero(mm)
                if n_flag:
                    pl[rng.choice(idx, size=n_flag, replace=False)] = 1.0
            pd.DataFrame({"date": csv["date"], "regime_bad_prob": pl}).to_csv(out / f"{stem}_{tag}_placebo{k}.csv", index=False); made.append(f"{stem}_{tag}_placebo{k}.csv")
            if emv is not None:
                both = np.where(np.isfinite(pl) | np.isfinite(emv), ((pl == 1) | (emv > 0.40)).astype(float), np.nan)
                pd.DataFrame({"date": csv["date"], "regime_bad_prob": both}).to_csv(out / f"{stem}_{tag}_placebo{k}_emv.csv", index=False); made.append(f"{stem}_{tag}_placebo{k}_emv.csv")
    json.dump({"stem": stem, "thresholds": dict(zip([f"{s:.2f}" for s in shares], thr_sel)), "files": made, "features": feats,
               "train_on": a.train_on, "calib": a.calib, "horizon": a.horizon,
               "cross_share": {f"{s:.2f}": {str(y): float(np.mean(prob[(yr == y) & np.isfinite(prob) & is_cross] > t)) for y in YEARS}
                               for s, t in zip(shares, thr_sel)}},
              open(out / f"{stem}_meta.json", "w"), ensure_ascii=False, indent=1)
    log(f"CSV записаны: {len(made) + 1} файлов в {out} (основной {stem}.csv)")
    (out / f"{stem}_report.txt").write_text("\n".join(lines) + "\n")


if __name__ == "__main__":
    main()
