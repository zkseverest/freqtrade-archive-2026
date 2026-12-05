"""
XLM Feature Cycle (фабрика) — Итерация 2, H3: пер-парная permutation-важность признаков
sl-головы (бриф §4.H3 «lean-чистка по FI/permutation XLM», агент 06: FI только per-pair,
per-year — без «средней температуры»).

Протокол максимально повторяет движок `MACrossFreqAI_4h` + `XGBoostMultiMACross`:
  • признаки — лаб-модули при PRIMARY (как в движке; проверено в Итерации 0);
  • метка sl-головы — 1.0 «стоп задет раньше тейка» на баре креста, 0.0 вне креста
    (без NaN-маски, запрет #24); эквивалент: барьерный исход `ma_cross_outcome` < −1
    (стоп = −1 − cost_r; таймаут клиппится к ≥ −1 − cost_r только при close ≤ стопа,
    что невозможно без касания low → строго различимо);
  • вес строки: ×30 на баре события, 1 вне (mp3b), регрессор XGB с параметрами конфига;
  • оценка — leave-one-year-out по IS-годам: обучение на всех барах остальных IS-лет,
    AUC предсказания против метки на СОБЫТИЯХ удержанного года; permutation-важность =
    падение AUC при перестановке признака на удержанных событиях (R повторов), усреднение
    по сидам модели. Отличие от движка (зафиксировано): окно обучения 2 года вместо
    скользящих 365 д / ретрейн 7 д — диагностика релевантности, не бэктест.

Запуск (из /home/dev/trade):
  python3 analytics/runs/_xfc_perm14.py --tag it2 [--cols path.json] [--repeats 10] [--seeds 42 43 44]
Выход: analytics/runs/xlm_fc/perm14_<tag>/{perm_by_year.csv, lean.json, summary.txt}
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
from xgboost import XGBRegressor

sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, "/home/dev/trade")

from signals import _ma_cross_core as core                       # noqa: E402
from feature_lab.core.pipeline import build_all_groups           # noqa: E402
from target_lab.targets.ma_cross_outcome import compute as t40   # noqa: E402

DATA_DIR = Path("/home/dev/trade/user-data-ai/data/binance/futures")
OUT_ROOT = Path("/home/dev/trade/analytics/runs/xlm_fc")
GROUPS = ["ma_geometry", "ma_geometry_ext", "ma_cross_context"]
# параметры модели = model_training_parameters конфига mp5_xlm520_v_q80_tc1 (сид задаётся отдельно)
XGB_PARAMS: dict = {
    "n_estimators": 400, "learning_rate": 0.02, "max_depth": 6, "min_child_weight": 10,
    "subsample": 0.7, "colsample_bytree": 0.7, "gamma": 0, "reg_alpha": 0.5, "reg_lambda": 2.0,
    "tree_method": "hist", "n_jobs": 4, "verbosity": 0,
}
# структурный набор weights-14 (sl-голова лайт-конструкции, конфиг референса; без префикса %-)
WEIGHTS14: list[str] = [
    "ma_cross_context__vol_rank_200", "ma_cross_context__rvol_20", "ma_cross_context__cusum_rate_96",
    "ma_cross_context__cusum_flips_96", "ma_cross_context__natr_14", "ma_geometry__dist_abs",
    "ma_cross_context__bb_width_20", "ma_cross_context__parkinson_20", "ma_cross_context__dist_high_m1",
    "ma_cross_context__dist_low_w1", "ma_cross_context__dist_low_w2", "ma_cross_context__range_w1",
    "ma_cross_context__squeeze_age", "ma_cross_context__cusum_last_sign_f",
]


def load_pair(pair: str) -> pd.DataFrame:
    """Свечи 4h futures из единственного источника данных ветки (user-data-ai)."""
    df = pd.read_feather(DATA_DIR / f"{pair}_USDT_USDT-4h-futures.feather").set_index("date")
    return df[~df.index.duplicated(keep="first")].sort_index()


def main() -> None:
    """Точка входа CLI."""
    ap = argparse.ArgumentParser(description="permutation-важность sl-головы, LOYO per-year")
    ap.add_argument("--pair", default="XLM")
    ap.add_argument("--short", type=int, default=5)
    ap.add_argument("--long", type=int, default=20)
    ap.add_argument("--kind", default="ema")
    ap.add_argument("--sl", type=float, default=1.5)
    ap.add_argument("--tp", type=float, default=3.0)
    ap.add_argument("--h", type=int, default=24)
    ap.add_argument("--years", type=int, nargs="+", default=[2023, 2024, 2025])
    ap.add_argument("--cols", default="", help="JSON-список признаков (с %- или без); по умолчанию weights-14")
    ap.add_argument("--repeats", type=int, default=10)
    ap.add_argument("--seeds", type=int, nargs="+", default=[42, 43, 44])
    ap.add_argument("--weight", type=float, default=30.0)
    ap.add_argument("--tag", default="it2")
    args = ap.parse_args()

    out = OUT_ROOT / f"perm14_{args.tag}"
    out.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []

    def say(s: str = "") -> None:
        print(s)
        lines.append(s)

    cols = WEIGHTS14
    if args.cols:
        cols = [c[2:] if c.startswith("%-") else c for c in json.loads(Path(args.cols).read_text())]

    df = load_pair(args.pair)
    X, _ = build_all_groups(df, GROUPS)
    missing = [c for c in cols if c not in X.columns]
    if missing:
        raise ValueError(f"нет признаков в лаборатории: {missing}")
    y = t40(df, horizon=args.h, sl_mult=args.sl, tp_mult=args.tp,
            short=args.short, long=args.long, kind=args.kind)
    ev = (core.cross_mask(df, args.short, args.long, args.kind) & y.notna()).to_numpy()
    sl = np.where(ev & (y.to_numpy(float) < -1.0), 1.0, 0.0)          # метка sl-головы движка
    w = np.where(ev, args.weight, 1.0)
    yrs = np.asarray(X.index.year)
    is_mask = np.isin(yrs, args.years)
    Xw = X[cols]
    say(f"пара {args.pair} · крест {args.kind} {args.short}/{args.long} · метка sl (стоп раньше тейка) "
        f"sl{args.sl}/tp{args.tp}×{args.h} · признаков {len(cols)} · годы {args.years} · "
        f"сиды {args.seeds} · повторов {args.repeats} · вес события ×{args.weight:g}")
    for yv in args.years:
        m = ev & (yrs == yv)
        say(f"  {yv}: событий {int(m.sum())} · стоп-первым {int(sl[m].sum())} ({100 * sl[m].mean():.1f}%)")

    rows: list[dict] = []
    base_rows: list[dict] = []
    for seed in args.seeds:
        rng = np.random.default_rng(1000 + seed)
        for hold in args.years:
            tr = is_mask & (yrs != hold)
            te = ev & (yrs == hold)
            model = XGBRegressor(**XGB_PARAMS, random_state=seed)
            model.fit(Xw[tr], sl[tr], sample_weight=w[tr])
            Xt = Xw[te]
            base = roc_auc_score(sl[te], model.predict(Xt))
            base_rows.append({"seed": seed, "year": hold, "auc": base, "n_ev": int(te.sum())})
            for f in cols:
                drops: list[float] = []
                for _ in range(args.repeats):
                    Xp = Xt.copy()
                    Xp[f] = rng.permutation(Xp[f].to_numpy())
                    drops.append(base - roc_auc_score(sl[te], model.predict(Xp)))
                rows.append({"feature": f, "seed": seed, "year": hold, "drop": float(np.mean(drops))})

    b = pd.DataFrame(base_rows)
    say("\nбазовый AUC sl-головы на удержанном годе (LOYO), по сидам:")
    for hold in args.years:
        v = b[b.year == hold].auc
        say(f"  {hold}: {' / '.join(f'{x:.3f}' for x in v)} → mean {v.mean():.3f}")
    say(f"  pooled mean {b.auc.mean():.3f}")

    r = pd.DataFrame(rows)
    piv = r.groupby(["feature", "year"])["drop"].mean().unstack("year")
    piv.columns = [f"drop_{c}" for c in piv.columns]
    piv["n_pos_years"] = (piv[[f"drop_{yv}" for yv in args.years]] > 0).sum(axis=1)
    piv["drop_mean"] = piv[[f"drop_{yv}" for yv in args.years]].mean(axis=1)
    piv["drop_min"] = piv[[f"drop_{yv}" for yv in args.years]].min(axis=1)
    # согласие сидов: доля (сид, год)-ячеек с положительным падением
    agree = r.assign(pos=r["drop"] > 0).groupby("feature").pos.mean()
    piv["seed_year_pos_share"] = agree
    piv = piv.sort_values("drop_mean", ascending=False)
    piv.to_csv(out / "perm_by_year.csv")
    say("\npermutation-важность (падение AUC при перестановке; среднее по сидам и повторам):")
    say(piv.to_string(float_format=lambda v: f"{v:.4f}"))

    strict = piv[piv.n_pos_years == len(args.years)].index.tolist()
    soft = piv[(piv.n_pos_years >= len(args.years) - 1) & (piv.drop_mean > 0)].index.tolist()
    say(f"\nlean-strict (падение > 0 во всех {len(args.years)} годах): {len(strict)} → {strict}")
    say(f"lean-soft (≥{len(args.years) - 1} из {len(args.years)} лет И среднее > 0): {len(soft)} → {soft}")
    lean = {
        "pair": args.pair, "years": args.years, "seeds": args.seeds, "repeats": args.repeats,
        "base_auc": {str(k): round(float(v), 4) for k, v in b.groupby("year").auc.mean().items()},
        "source_cols": cols,
        "lean_strict": [f"%-{c}" for c in strict],
        "lean_soft": [f"%-{c}" for c in soft],
    }
    (out / "lean.json").write_text(json.dumps(lean, ensure_ascii=False, indent=1))
    (out / "summary.txt").write_text("\n".join(lines) + "\n")
    say(f"\nвыход: {out}")


if __name__ == "__main__":
    main()
