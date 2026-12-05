"""
Фаза C (§17.3 журнала ветки): калибровка пространства вариантов модели на синтетических метках.

ПРИНЦИП. Признаки — НАСТОЯЩИЕ (события крестов реальных пар, реальные распределения и корреляции);
метка — СИНТЕТИЧЕСКАЯ, из известного правила с заданной истинной силой связи (oracle AUC).
Истина известна → можно измерить, что из неё восстанавливает каждая конфигурация модели при каждом
объёме данных, каков шум измерителя и разрыв train−OOS при известном сигнале.

ГЕНЕРАЦИЯ МЕТКИ. s = стандартизованная линейная комбинация 4 реальных признаков (знак «ниже
волатильность → выше P(стоп)» как в §9.4); y ~ Бернулли(sigmoid(a·s + b)); `a` калибруется
бисекцией под целевой oracle-AUC (AUC самого s против y), `b` — под базовую долю стопов ≈ 0.57.
Вариант «слом режима»: после заданной доли выборки знак s переворачивается.

КОНВЕЙЕР. Панель событий всех пар в хронологическом порядке (режим «стек»); скользящее обучение
по СОБЫТИЯМ: train = прошлые `--train-ev` событий, test = следующие 50, шаг 50. Метрики:
oracle-AUC на тестовых событиях (потолок), OOS-AUC модели (на рангах внутри тестового блока —
без дрейфа калибровки), средний AUC на обучении (разрыв).

ЗАПУСК (полная сетка ≈ 1.5–2 ч на 6 ядрах):
  python3 analytics/runs/_stk_synth_calib.py --events <events.parquet> --out <dir>
  python3 analytics/runs/_stk_synth_calib.py --build-events   # только собрать матрицу событий
"""
from __future__ import annotations

import argparse
import sys
import time
import warnings
from pathlib import Path

warnings.filterwarnings("ignore")

import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score
from xgboost import XGBRegressor

_ROOT = Path(__file__).resolve().parents[2]
for _p in (str(_ROOT), str(_ROOT / "analytics")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

C = "ma_cross_context__"
G = "ma_geometry__"
#: 14 признаков стоп-головы (§3.2) — вход моделей
FEATURES = [C + "vol_rank_200", C + "rvol_20", C + "cusum_rate_96", C + "cusum_flips_96",
            C + "natr_14", G + "dist_abs", C + "bb_width_20", C + "parkinson_20",
            C + "dist_high_m1", C + "dist_low_w1", C + "dist_low_w2", C + "range_w1",
            C + "squeeze_age", C + "cusum_last_sign_f"]
#: правило истинной метки: (признак, вес); знаки — по §9.4 (ниже волатильность → выше P(стоп))
SIGNAL = [(C + "vol_rank_200", -1.0), (C + "rvol_20", -0.5),
          (C + "range_w1", 0.5), (C + "dist_low_w1", 0.3)]

CONFIGS: dict[str, dict] = {
    "v0": {"kind": "xgb", "n_estimators": 400, "max_depth": 6, "mcw_abs": 10},
    "d2_n100_f20": {"kind": "xgb", "n_estimators": 100, "max_depth": 2, "mcw_frac": 0.20},
    "d2_n100_f05": {"kind": "xgb", "n_estimators": 100, "max_depth": 2, "mcw_frac": 0.05},
    "logistic": {"kind": "logit"},
}
XGB_BASE = dict(learning_rate=0.02, subsample=0.7, colsample_bytree=0.7, gamma=0,
                reg_alpha=0.5, reg_lambda=2.0, tree_method="hist", verbosity=0)


def build_events(data_dir: str, out_path: Path, min_history: str = "2022-07-01") -> None:
    """Матрица событий: кресты PRIMARY e10/50 4h всех пар с историей, 14 признаков + дата/пара."""
    from feature_lab.core.pipeline import build_all_groups
    from analytics.signals.ma_cross_any import compute as cross_mask
    frames = []
    for f in sorted(Path(data_dir).glob("*-4h-futures.feather")):
        pair = f.name.split("_")[0]
        df = pd.read_feather(f).set_index("date")
        df = df[~df.index.duplicated(keep="first")].sort_index()
        if df.empty or df.index.min() > pd.Timestamp(min_history, tz="UTC"):
            continue
        X, _ = build_all_groups(df, ["ma_geometry", "ma_geometry_ext", "ma_cross_context"])
        m = cross_mask(df).fillna(False).to_numpy(bool)
        E = X.loc[m, FEATURES].dropna()
        E["pair"] = pair
        frames.append(E.reset_index())
        print(f"  {pair}: {len(E)} событий", flush=True)
    ev = pd.concat(frames, ignore_index=True).sort_values("date").reset_index(drop=True)
    ev.to_parquet(out_path, index=False)
    print(f"итого {len(ev)} событий, {ev.pair.nunique()} пар → {out_path}")


def make_labels(E: pd.DataFrame, auc_target: float, rng: np.random.Generator,
                base_rate: float = 0.57, flip_at: float | None = None
                ) -> tuple[np.ndarray, np.ndarray, float]:
    """Синтетическая метка с oracle-AUC ≈ auc_target; возвращает (y, s, достигнутый oracle)."""
    z = np.zeros(len(E))
    for col, w in SIGNAL:
        v = E[col].to_numpy(float)
        z += w * (v - np.nanmean(v)) / (np.nanstd(v) + 1e-12)
    s = (z - z.mean()) / (z.std() + 1e-12)
    if flip_at is not None:
        k = int(len(s) * flip_at)
        s = s.copy()
        s[k:] = -s[k:]
    if auc_target <= 0.501:
        y = (rng.random(len(s)) < base_rate).astype(float)
        return y, s, 0.5
    lo, hi = 0.01, 8.0
    for _ in range(24):                      # бисекция по силе связи
        a = (lo + hi) / 2
        p = 1.0 / (1.0 + np.exp(-(a * s)))
        p *= base_rate / p.mean()
        y = (rng.random(len(s)) < np.clip(p, 0, 1)).astype(float)
        auc = roc_auc_score(y, s)
        if auc < auc_target:
            lo = a
        else:
            hi = a
    return y, s, float(auc)


def _fit(cfg: dict, Xtr: np.ndarray, ytr: np.ndarray, Xte: np.ndarray,
         seed: int) -> tuple[np.ndarray, float]:
    """Обучение одной конфигурации; возвращает (предсказания, AUC на обучении)."""
    if cfg["kind"] == "logit":
        mu, sd = Xtr.mean(0), Xtr.std(0) + 1e-12
        m = LogisticRegression(max_iter=500, C=1.0)
        m.fit((Xtr - mu) / sd, ytr)
        tr = m.predict_proba((Xtr - mu) / sd)[:, 1]
        te = m.predict_proba((Xte - mu) / sd)[:, 1]
    else:
        mcw = cfg.get("mcw_abs") or max(1, int(round(cfg["mcw_frac"] * len(ytr))))
        m = XGBRegressor(**XGB_BASE, n_estimators=cfg["n_estimators"],
                         max_depth=cfg["max_depth"], min_child_weight=mcw,
                         random_state=seed, n_jobs=4)
        m.fit(Xtr, ytr)
        tr, te = m.predict(Xtr), m.predict(Xte)
    ok = len(set(ytr.tolist())) > 1
    return te, float(roc_auc_score(ytr, tr)) if ok else float("nan")


def run_cell(E: pd.DataFrame, n_events: int, auc_target: float, config: str, replica: int,
             train_ev: int, flip_at: float | None) -> dict:
    """Одна ячейка карты: подвыборка N событий → метка → walk-forward → метрики."""
    rng = np.random.default_rng(10_000 * replica + int(auc_target * 1000) + n_events)
    idx = np.sort(rng.choice(len(E), size=min(n_events, len(E)), replace=False))
    S = E.iloc[idx].reset_index(drop=True)
    y, s, oracle_all = make_labels(S, auc_target, rng, flip_at=flip_at)
    X = S[FEATURES].to_numpy(float)
    cfg = CONFIGS[config]
    step = 50
    preds, ys, oracle_te, chunk_ids, tr_aucs = [], [], [], [], []
    cid = 0
    for start in range(train_ev, len(S) - 1, step):
        te_end = min(start + step, len(S))
        Xtr, ytr = X[start - train_ev:start], y[start - train_ev:start]
        Xte = X[start:te_end]
        pred, tr_auc = _fit(cfg, Xtr, ytr, Xte, seed=42 + replica)
        preds.append(pred)
        ys.append(y[start:te_end])
        oracle_te.append(s[start:te_end])
        chunk_ids.append(np.full(te_end - start, cid))
        tr_aucs.append(tr_auc)
        cid += 1
    if not preds:
        return {}
    p = np.concatenate(preds)
    yy = np.concatenate(ys)
    ss = np.concatenate(oracle_te)
    ch = np.concatenate(chunk_ids)
    # ранги внутри тестового блока — убирают дрейф калибровки между окнами
    pr = pd.Series(p).groupby(ch).rank(pct=True).to_numpy()
    ok = len(set(yy.tolist())) > 1
    return {"n_events": n_events, "auc_true": auc_target, "config": config, "replica": replica,
            "flip": flip_at if flip_at is not None else 0.0,
            "n_oos": len(yy), "n_fits": cid,
            "oracle_auc": round(float(roc_auc_score(yy, ss)) if ok else np.nan, 4),
            "auc_oos": round(float(roc_auc_score(yy, p)) if ok else np.nan, 4),
            "auc_oos_rank": round(float(roc_auc_score(yy, pr)) if ok else np.nan, 4),
            "train_auc": round(float(np.nanmean(tr_aucs)), 4)}


def main() -> None:
    ap = argparse.ArgumentParser(description="Синтетическая калибровка модельного пространства (§17.3)")
    ap.add_argument("--data-dir", dest="data_dir",
                    default="/home/dev/trade/user-data-ai/data/binance/futures")
    ap.add_argument("--events", default=str(_ROOT / "analytics/runs/synth_calib/events_32p.parquet"))
    ap.add_argument("--build-events", dest="build_events", action="store_true")
    ap.add_argument("--out", default=str(_ROOT / "analytics/runs/synth_calib"))
    ap.add_argument("--n-grid", dest="n_grid", default="500,1500,3000,6000")
    ap.add_argument("--auc-grid", dest="auc_grid", default="0.50,0.55,0.60")
    ap.add_argument("--configs", default=",".join(CONFIGS))
    ap.add_argument("--replicas", type=int, default=8)
    ap.add_argument("--train-ev", dest="train_ev", type=int, default=500)
    ap.add_argument("--flip", type=float, default=None,
                    help="доля выборки, после которой знак связи переворачивается (слом режима)")
    args = ap.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    ev_path = Path(args.events)
    if args.build_events or not ev_path.exists():
        build_events(args.data_dir, ev_path)
        if args.build_events:
            return
    E = pd.read_parquet(ev_path)
    print(f"событий {len(E)}, пар {E.pair.nunique()}, "
          f"{str(E.date.min())[:10]} … {str(E.date.max())[:10]}")

    n_grid = [int(x) for x in args.n_grid.split(",")]
    auc_grid = [float(x) for x in args.auc_grid.split(",")]
    configs = [c.strip() for c in args.configs.split(",")]
    tag = f"_flip{args.flip}" if args.flip else ""
    res_path = out / f"synth_calib{tag}.csv"
    done = set()
    if res_path.exists():
        old = pd.read_csv(res_path)
        done = set(map(tuple, old[["n_events", "auc_true", "config", "replica"]]
                       .astype(str).to_numpy()))
    rows = []
    t0 = time.time()
    total = len(n_grid) * len(auc_grid) * len(configs) * args.replicas
    k = 0
    for n in n_grid:
        for at in auc_grid:
            for cfg in configs:
                for rep in range(args.replicas):
                    k += 1
                    if (str(n), str(at), cfg, str(rep)) in done:
                        continue
                    r = run_cell(E, n, at, cfg, rep, args.train_ev, args.flip)
                    if r:
                        rows.append(r)
                    if rows and (len(rows) % 10 == 0 or k == total):
                        new = pd.DataFrame(rows)
                        if res_path.exists():
                            new = pd.concat([pd.read_csv(res_path), new], ignore_index=True)
                            rows = []
                            new.to_csv(res_path, index=False)
                        else:
                            new.to_csv(res_path, index=False)
                            rows = []
                    print(f"[{k}/{total}] N={n} true={at} {cfg} rep={rep} "
                          f"({time.time()-t0:.0f}s)", flush=True)
    if rows:
        new = pd.DataFrame(rows)
        if res_path.exists():
            new = pd.concat([pd.read_csv(res_path), new], ignore_index=True)
        new.to_csv(res_path, index=False)

    t = pd.read_csv(res_path)
    summ = (t.groupby(["auc_true", "n_events", "config"])
            .agg(oracle=("oracle_auc", "mean"), oos=("auc_oos_rank", "mean"),
                 sd=("auc_oos_rank", "std"), train=("train_auc", "mean"),
                 reps=("replica", "nunique")).round(4).reset_index())
    summ.to_csv(out / f"synth_calib_summary{tag}.csv", index=False)
    print(summ.to_string(index=False))
    print(f"\nготово: {res_path}")


if __name__ == "__main__":
    main()
