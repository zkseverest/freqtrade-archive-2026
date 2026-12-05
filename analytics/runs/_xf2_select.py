"""
XLM Feature Cycle 2 — отбор индивидуальных признаков под каркас EmV (бриф
`agent/factory/briefs/XLM_feature_cycle2_2026-08.md` §4.A; протокол P3 вне конвейера feature_lab —
конвейер не принимает внешние колонки состояния и маску по CSV детектора, бриф §5).

Пул (131): 129 лаб-признаков при PRIMARY (как считает движок `MACrossFreqAI_4h`) + `vol_rank`
(`vol_state.vol_rank`, 1:1 с гейтом и признаком `%-vol_rank` движка) + `regime_bad_prob` (CSV
детектора EmV, merge_asof backward как `vol_state.load_regime`).
Метки голов — порт `MACrossFreqAI_4h._build_heads` 1:1: sl — «стоп раньше тейка», tp — «тейк раньше
стопа»; на всех барах, вне креста 0 (запрет #24), баланс — весом ×30 на баре события (как в движке).
Выборки оценки: (a) все события креста IS-годов; (b) события, пропускаемые гейтом EmV
(regime_bad_prob ≤ gate_p; NaN = гейт молчит) — та выборка, которой торгует кандидат.
Обучение permutation-моделей — как в движке: ВСЕ бары остальных IS-лет (гейт обучение не режет).

Шаги: MI top-N на событиях выборки → permutation LOYO по IS-годам (падение AUC на событиях выборки
удержанного года; R повторов × сиды) → стабильность (падение > 0 в ≥ 2 из 3 фолдов и среднее > 0)
→ дедуп |corr| > 0.90 (на событиях выборки; остаётся признак с большим падением) → VIF > 10 → ядро
≤ max_core по среднему падению. Пустое ядро — легальный ответ «набора нет».

Запуск (из /home/dev/trade):
  python3 analytics/runs/_xf2_select.py --head sl --sample a --tag it1 [--repeats 5] [--seeds 42 43 44]
      [--mi-top 60] [--max-core 14] [--quick]
Выход: analytics/runs/xlm_fc2/sel_<tag>_<head><sample>/{mi.csv, perm_by_year.csv, core.json, core_corr.csv,
       pool.json, summary.txt}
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
from sklearn.feature_selection import mutual_info_classif
from sklearn.metrics import roc_auc_score
from xgboost import XGBRegressor

sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/user-data-ai/strategies_macross")

import vol_state                                                 # noqa: E402
from signals import _ma_cross_core as core                       # noqa: E402
from feature_lab.core.pipeline import build_all_groups           # noqa: E402
from feature_lab.core.selection import compute_vif               # noqa: E402

DATA_DIR = Path("/home/dev/trade/user-data-ai/data/binance/futures")
REGIME_CSV = Path("/home/dev/trade/user-data-ai/configs/regime/A_d30_Em_volrank.csv")
OUT_ROOT = Path("/home/dev/trade/analytics/runs/xlm_fc2")
GROUPS = ["ma_geometry", "ma_geometry_ext", "ma_cross_context"]
STATE_COLS = ["vol_rank", "regime_bad_prob"]
# параметры модели = model_training_parameters конфига EmV (сид задаётся отдельно)
XGB_PARAMS: dict = {
    "n_estimators": 400, "learning_rate": 0.02, "max_depth": 6, "min_child_weight": 10,
    "subsample": 0.7, "colsample_bytree": 0.7, "gamma": 0, "reg_alpha": 0.5, "reg_lambda": 2.0,
    "tree_method": "hist", "n_jobs": 4, "verbosity": 0,
}


def load_pair(pair: str) -> pd.DataFrame:
    """Свечи 4h futures из единственного источника данных ветки (user-data-ai)."""
    df = pd.read_feather(DATA_DIR / f"{pair}_USDT_USDT-4h-futures.feather").set_index("date")
    return df[~df.index.duplicated(keep="first")].sort_index()


def regime_prob(index: pd.DatetimeIndex) -> np.ndarray:
    """Колонка детектора по датам баров (merge_asof backward, допуск 4h) — как `vol_state.load_regime`."""
    ext = pd.read_csv(REGIME_CSV)
    ext["date"] = pd.to_datetime(ext["date"], utc=True).astype("datetime64[ns, UTC]")
    ext = ext.sort_values("date")[["date", vol_state.REGIME_COL]]
    left = pd.DataFrame({"date": pd.to_datetime(index, utc=True).astype("datetime64[ns, UTC]")})
    merged = pd.merge_asof(left, ext, on="date", direction="backward", tolerance=pd.Timedelta(hours=4))
    return merged[vol_state.REGIME_COL].to_numpy(float)


def build_heads(df: pd.DataFrame, sp: int, lp: int, kind: str, H: int, sl_m: float, tp_m: float
                ) -> tuple[np.ndarray, dict[str, np.ndarray]]:
    """Порт `MACrossFreqAI_4h._build_heads`: маска валидных событий и метки tp/sl (0/1 на всех барах)."""
    n = len(df)
    op = df["open"].to_numpy(float)
    hi_a, lo_a = df["high"].to_numpy(float), df["low"].to_numpy(float)
    a = core.atr(df).to_numpy(float)
    cd = core.cross_dir(df, sp, lp, kind).to_numpy(float)
    ev = np.zeros(n, dtype=bool)
    out = {name: np.zeros(n, dtype=float) for name in ("tp", "sl")}
    for t in range(n - H - 1):
        d = cd[t]
        if d == 0.0:
            continue
        atr_t, entry = a[t], op[t + 1]
        if not np.isfinite(atr_t) or atr_t <= 0 or not np.isfinite(entry):
            continue
        ev[t] = True
        hh = hi_a[t + 1: t + 1 + H]
        ll = lo_a[t + 1: t + 1 + H]
        if d > 0:
            tp_hits, sl_hits = hh >= entry + tp_m * atr_t, ll <= entry - sl_m * atr_t
        else:
            tp_hits, sl_hits = ll <= entry - tp_m * atr_t, hh >= entry + sl_m * atr_t
        tp_i = int(np.argmax(tp_hits)) if tp_hits.any() else H + 1
        sl_i = int(np.argmax(sl_hits)) if sl_hits.any() else H + 1
        if tp_i < sl_i:
            out["tp"][t] = 1.0
        elif sl_i <= H:
            out["sl"][t] = 1.0
    return ev, out


def dedup_corr(Xe: pd.DataFrame, ranked: list[str], threshold: float) -> tuple[list[str], list[tuple]]:
    """Жадный дедуп по |corr|>threshold в порядке ранга (первый = сильнейший остаётся)."""
    keep: list[str] = []
    dropped: list[tuple] = []
    corr = Xe[ranked].corr().abs()
    for f in ranked:
        hit = [k for k in keep if corr.loc[f, k] > threshold]
        if hit:
            dropped.append((f, hit[0], round(float(corr.loc[f, hit[0]]), 3)))
        else:
            keep.append(f)
    return keep, dropped


def engine_name(col: str) -> str:
    """Имя колонки в движке: `%-vol_rank` / `%-regime_bad_prob` / `%-<группа>__<признак>`."""
    return f"%-{col}"


def main() -> None:
    """Точка входа CLI."""
    global REGIME_CSV
    ap = argparse.ArgumentParser(description="отбор признаков голов под каркас EmV (XLM Feature Cycle 2)")
    ap.add_argument("--pair", default="XLM")
    ap.add_argument("--short", type=int, default=5)
    ap.add_argument("--long", type=int, default=20)
    ap.add_argument("--kind", default="ema")
    ap.add_argument("--sl", type=float, default=1.5)
    ap.add_argument("--tp", type=float, default=3.0)
    ap.add_argument("--h", type=int, default=24)
    ap.add_argument("--years", type=int, nargs="+", default=[2023, 2024, 2025])
    ap.add_argument("--head", choices=["sl", "tp"], required=True)
    ap.add_argument("--sample", choices=["a", "b"], required=True)
    ap.add_argument("--gate-p", type=float, default=0.6)
    ap.add_argument("--mi-top", type=int, default=60)
    ap.add_argument("--repeats", type=int, default=5)
    ap.add_argument("--seeds", type=int, nargs="+", default=[42, 43, 44])
    ap.add_argument("--weight", type=float, default=30.0)
    ap.add_argument("--min-years", type=int, default=2, help="стабильность: падение > 0 в ≥ N фолдах")
    ap.add_argument("--corr", type=float, default=0.90)
    ap.add_argument("--vif", type=float, default=10.0)
    ap.add_argument("--max-core", type=int, default=14)
    ap.add_argument("--tag", default="it1")
    ap.add_argument("--regime-csv", default=str(REGIME_CSV), help="CSV детектора пары (EmV pool: configs/regime/<PAIR>_A_d30_Em_volrank.csv)")
    ap.add_argument("--out-root", default=str(OUT_ROOT), help="каталог результатов (EmV pool: analytics/runs/emv_pool/<PAIR>)")
    ap.add_argument("--quick", action="store_true", help="smoke: 1 сид, 2 повтора, MI top-30")
    args = ap.parse_args()
    if args.quick:
        args.seeds, args.repeats, args.mi_top = [42], 2, 30
    REGIME_CSV = Path(args.regime_csv)

    out = Path(args.out_root) / f"sel_{args.tag}_{args.head}{args.sample}"
    out.mkdir(parents=True, exist_ok=True)
    lines: list[str] = []

    def say(s: str = "") -> None:
        print(s)
        lines.append(s)

    # ── пул 131 ────────────────────────────────────────────────────────────────
    df = load_pair(args.pair)
    sp, lp, kd = core.primary_params()
    X, _ = build_all_groups(df, GROUPS)
    X = X.copy()
    X["vol_rank"] = vol_state.vol_rank(df).to_numpy(float)
    X["regime_bad_prob"] = regime_prob(X.index)
    pool = list(X.columns)
    say(f"PRIMARY признаков (как в движке): {kd} {sp}/{lp}; крест события/метки: {args.kind} {args.short}/{args.long}; "
        f"метка sl{args.sl}/tp{args.tp}×{args.h}; пул {len(pool)} (лаб {len(pool) - 2} + {STATE_COLS})")

    # ── события, метки голов, выборки ───────────────────────────────────────────
    ev, heads = build_heads(df, args.short, args.long, args.kind, args.h, args.sl, args.tp)
    yrs = np.asarray(X.index.year)
    is_mask = np.isin(yrs, args.years)
    rb = X["regime_bad_prob"].to_numpy(float)
    gate_pass = ~(rb > args.gate_p)                      # NaN → True (гейт молчит), как vol_state.entry_gate
    sample = ev & is_mask & (gate_pass if args.sample == "b" else True)
    y_all = heads[args.head]
    w = np.where(ev, args.weight, 1.0)
    say(f"голова {args.head} · выборка ({args.sample}) · событий IS всего {int((ev & is_mask).sum())}, "
        f"в выборке {int(sample.sum())}")
    for yv in args.years:
        m_all = ev & (yrs == yv)
        m_s = sample & (yrs == yv)
        say(f"  {yv}: событий {int(m_all.sum())} · в выборке {int(m_s.sum())} · "
            f"tp-первым {int(heads['tp'][m_s].sum())} ({100 * heads['tp'][m_s].mean():.1f}%) · "
            f"sl-первым {int(heads['sl'][m_s].sum())} ({100 * heads['sl'][m_s].mean():.1f}%)")
    nan_share = X.loc[sample].isna().mean()
    say(f"NaN на событиях выборки: max {nan_share.max():.3f} ({nan_share.idxmax()}), колонок с NaN>0: {int((nan_share > 0).sum())}")

    # ── MI top-N на событиях выборки ────────────────────────────────────────────
    Xs = X.loc[sample]
    ys = y_all[sample]
    Xs_f = Xs.fillna(Xs.median())
    mi = pd.Series(mutual_info_classif(Xs_f, ys.astype(int), random_state=42), index=pool).sort_values(ascending=False)
    mi.to_csv(out / "mi.csv", header=["mi"])
    top = mi.head(args.mi_top).index.tolist()
    say(f"\nMI top-{args.mi_top} (события выборки, n={len(Xs)}): лидеры "
        + ", ".join(f"{f} {v:.4f}" for f, v in mi.head(8).items()))
    say("  состояние: " + ", ".join(f"{c} MI {mi[c]:.4f} ранг {int(mi.index.get_loc(c)) + 1}" for c in STATE_COLS))

    # ── permutation LOYO (обучение как в движке: все бары остальных IS-лет) ───────
    Xw = X[top]
    rows: list[dict] = []
    base_rows: list[dict] = []
    for seed in args.seeds:
        rng = np.random.default_rng(1000 + seed)
        for hold in args.years:
            tr = is_mask & (yrs != hold)
            te = sample & (yrs == hold)
            if y_all[te].sum() < 5 or (1 - y_all[te]).sum() < 5:
                say(f"  ⚠️ {hold}: мало событий класса в выборке — фолд пропущен")
                continue
            model = XGBRegressor(**XGB_PARAMS, random_state=seed)
            model.fit(Xw[tr], y_all[tr], sample_weight=w[tr])
            Xt = Xw[te]
            base = roc_auc_score(y_all[te], model.predict(Xt))
            base_rows.append({"seed": seed, "year": hold, "auc": base, "n_ev": int(te.sum())})
            for f in top:
                drops: list[float] = []
                for _ in range(args.repeats):
                    Xp = Xt.copy()
                    Xp[f] = rng.permutation(Xp[f].to_numpy())
                    drops.append(base - roc_auc_score(y_all[te], model.predict(Xp)))
                rows.append({"feature": f, "seed": seed, "year": hold, "drop": float(np.mean(drops))})

    b = pd.DataFrame(base_rows)
    say(f"\nбазовый AUC головы {args.head} на событиях выборки удержанного года (LOYO), по сидам {args.seeds}:")
    for hold in args.years:
        v = b[b.year == hold].auc
        if len(v):
            say(f"  {hold}: {' / '.join(f'{x:.3f}' for x in v)} → mean {v.mean():.3f} (n_ev {int(b[b.year == hold].n_ev.iloc[0])})")
    say(f"  pooled mean {b.auc.mean():.3f}")

    r = pd.DataFrame(rows)
    piv = r.groupby(["feature", "year"])["drop"].mean().unstack("year")
    ycols = [c for c in piv.columns]
    piv.columns = [f"drop_{c}" for c in ycols]
    dcols = [f"drop_{c}" for c in ycols]
    piv["n_pos_years"] = (piv[dcols] > 0).sum(axis=1)
    piv["drop_mean"] = piv[dcols].mean(axis=1)
    piv["drop_min"] = piv[dcols].min(axis=1)
    piv["seed_year_pos_share"] = r.assign(pos=r["drop"] > 0).groupby("feature").pos.mean()
    piv["mi"] = mi.reindex(piv.index)
    piv = piv.sort_values("drop_mean", ascending=False)
    piv.to_csv(out / "perm_by_year.csv")
    say(f"\npermutation-важность (падение AUC; среднее по сидам и повторам), top-15 из {len(piv)}:")
    say(piv.head(15).to_string(float_format=lambda v: f"{v:.4f}"))

    # ── стабильность → дедуп → VIF → ядро ───────────────────────────────────────
    stable = piv[(piv.n_pos_years >= args.min_years) & (piv.drop_mean > 0)].index.tolist()
    say(f"\nстабильные (падение > 0 в ≥ {args.min_years} из {len(ycols)} фолдов И среднее > 0): {len(stable)}")
    Xe = Xs
    keep, dropped = dedup_corr(Xe, stable, args.corr) if stable else ([], [])
    say(f"дедуп |corr|>{args.corr}: осталось {len(keep)}, снято {len(dropped)}")
    for f, k, c in dropped:
        say(f"  − {f} (corr {c} c {k})")
    vif_dropped: list[tuple] = []
    core_set = list(keep)
    while len(core_set) > 1:
        vif = compute_vif(Xe[core_set].dropna(), max_features=80)
        worst = vif.idxmax()
        if float(vif.max()) <= args.vif:
            break
        vif_dropped.append((worst, round(float(vif.max()), 2)))
        core_set.remove(worst)
    say(f"VIF>{args.vif}: снято {len(vif_dropped)} {vif_dropped}; после VIF {len(core_set)}")
    truncated = core_set[args.max_core:]
    core_set = core_set[: args.max_core]
    if truncated:
        say(f"усечение до max_core {args.max_core}: снято {len(truncated)} (хвост по среднему падению)")
    if core_set:
        vif = compute_vif(Xe[core_set].dropna(), max_features=80) if len(core_set) > 1 else pd.Series()
        say("max VIF ядра: " + (f"{float(vif.max()):.2f}" if len(vif) else "n/a"))
        Xe[core_set].corr().to_csv(out / "core_corr.csv")
        say(f"\nЯДРО ({len(core_set)}): " + ", ".join(
            f"{f}[{piv.loc[f, 'drop_mean']:.4f}/{int(piv.loc[f, 'n_pos_years'])}]" for f in core_set))
    else:
        say("\nЯДРО ПУСТО — «набора нет» для этой головы/выборки (легальный ответ)")
    core_json = {
        "pair": args.pair, "cross": [args.kind, args.short, args.long],
        "label": {"head": args.head, "sl": args.sl, "tp": args.tp, "h": args.h}, "sample": args.sample,
        "gate_p": args.gate_p, "years": args.years, "seeds": args.seeds, "repeats": args.repeats,
        "n_events_sample": int(sample.sum()), "pos_share": round(float(ys.mean()), 4),
        "base_auc": {str(k): round(float(v), 4) for k, v in b.groupby("year").auc.mean().items()},
        "mi_top": top, "stable": stable, "corr_dropped": dropped, "vif_dropped": vif_dropped,
        "truncated": truncated, "core": core_set, "engine_cols": [engine_name(c) for c in core_set],
    }
    (out / "core.json").write_text(json.dumps(core_json, ensure_ascii=False, indent=1))
    (out / "pool.json").write_text(json.dumps({"pool": pool, "engine_cols": [engine_name(c) for c in pool]},
                                              ensure_ascii=False, indent=1))
    (out / "summary.txt").write_text("\n".join(lines) + "\n")
    say(f"\nвыход: {out}")


if __name__ == "__main__":
    main()
