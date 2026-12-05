"""
Единые метрики для прогонов стенда «стек против попарного» (§10.2 п.7 журнала ветки).

Применяется к любому каталогу с `preds_*.parquet` (stk1 первой сессии и stk2 второй):
приводит все конфигурации к одной системе оценки, где вопрос вообще разрешим —
pooled по девяти парам, gate-space, парный bootstrap.

ЧТО СЧИТАЕТСЯ
  1. gate-space: перцентиль предсказания среди `--pred-window` ПРОШЛЫХ событий пары
     (min `--pred-min`) — ровно та величина, по которой строится порог вето `slveto`.
     Сырой pooled-AUC склеивает ~150 недельных моделей с разной калибровкой и занижает оценку.
  2. AUC (сырой и gate-space) pooled по парам и per-pair, по годам и на IS; mean ± σ по сидам.
  3. Парный bootstrap разности AUC между конфигурациями (одни и те же события) → CI95.
  4. Якорь `vol_rank_200`: знак a priori (ниже ранг волатильности → выше P(стоп), §9.4)
     и адаптивный знак (по `--anchor-window` прошлым событиям пары).
  5. Деньги в R: ΣR / PF_R / WR / n pooled по парам за IS при q ∈ `--q`, строки «база»
     (все кресты) и «правило vol_rank < x» без обучения.
  6. Важность: ρ рангов между парами (Spearman / Kendall / взвешенный τ) с исключением
     заданных признаков; Жаккар наборов признаков между парами.

ЗАПУСК
  python3 analytics/runs/_stk_audit_report.py --dir analytics/runs/stk2 \
      --pairs XLM,XRP,ATOM,AVAX,DOGE,BAND,FIL,SOL,LINK --out-prefix audit
  python3 analytics/runs/_stk_audit_report.py --dir analytics/runs/stk2 \
      --compare "pair:ev|stack:ev" --compare "pair:ev|pair:"      # пары конфигураций для bootstrap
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
from scipy.stats import kendalltau, spearmanr, weightedtau
from sklearn.metrics import roc_auc_score

_ROOT = Path(__file__).resolve().parents[2]
for _p in (str(_ROOT), str(_ROOT / "analytics")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

IS_YEARS = (2023, 2024, 2025)   # переопределяется флагом `--years` (§14.3: удержание 2025/2026)


# ─────────────────────────────────────────────────────────────────────────────
# Служебное
# ─────────────────────────────────────────────────────────────────────────────
def auc(y: np.ndarray, p: np.ndarray) -> float:
    """AUC; NaN, если один класс или мало точек."""
    ok = np.isfinite(y) & np.isfinite(p)
    if ok.sum() < 10 or len(set(y[ok].tolist())) < 2:
        return float("nan")
    return float(roc_auc_score(y[ok], p[ok]))


def gate_space(s: pd.Series, window: int, min_ev: int) -> pd.Series:
    """
    Перцентиль значения среди `window` ПРОШЛЫХ событий пары (как порог вето, `shift(1)`).

    Возвращает долю прошлых событий со значением меньше текущего; NaN, пока прошлых < min_ev.
    """
    v = s.to_numpy(float)
    out = np.full(len(v), np.nan)
    for i in range(len(v)):
        past = v[max(0, i - window):i]
        past = past[np.isfinite(past)]
        if len(past) >= min_ev and np.isfinite(v[i]):
            out[i] = float((past < v[i]).mean())
    return pd.Series(out, index=s.index)


def pf_r(r: np.ndarray) -> float:
    """Profit factor в R-единицах."""
    pos, neg = float(np.sum(r[r > 0])), float(-np.sum(r[r < 0]))
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def maxdd_r(r: np.ndarray) -> float:
    """Максимальная просадка кумулятивного ряда R."""
    if r.size == 0:
        return 0.0
    cum = np.cumsum(r)
    peak = np.maximum.accumulate(np.concatenate([[0.0], cum]))[1:]
    return float(np.max(peak - cum))


# ─────────────────────────────────────────────────────────────────────────────
# Загрузка прогонов и якорей
# ─────────────────────────────────────────────────────────────────────────────
def parse_name(path: Path) -> dict:
    """Из `preds_<arm>[_<tag>][_mcw<k>]_s<seed>.parquet` — arm, tag, mcw, seed."""
    parts = path.stem.split("_")
    arm = parts[1]
    seed = int([x for x in parts if x.startswith("s") and x[1:].isdigit()][-1][1:])
    mcw_p = [x for x in parts if x.startswith("mcw")]
    tag = "_".join(x for x in parts[2:]
                   if not (x.startswith("s") and x[1:].isdigit()) and not x.startswith("mcw"))
    return {"arm": arm, "tag": tag, "mcw": int(mcw_p[0][3:]) if mcw_p else 10, "seed": seed}


def load_runs(d: Path, window: int, min_ev: int,
              years: tuple[int, ...] | None = None) -> dict[tuple, pd.DataFrame]:
    """
    Все `preds_*` каталога (кроме shuffle) с добавленным gate-space и годом.

    `years` — годы, оставляемые в выборке. Отсечка выполняется ПОСЛЕ расчёта gate-space
    (перцентиль строится по прошлым событиям пары, ему нужна вся история), поэтому
    удержание лет (§14.3) не меняет самих величин, а только состав оцениваемых событий.
    """
    runs: dict[tuple, pd.DataFrame] = {}
    for f in sorted(d.glob("preds_*.parquet")):
        if f.name.startswith("preds_shuffle"):
            continue
        meta = parse_name(f)
        df = pd.read_parquet(f)
        df = df[df["head"] == "sl"].copy() if "head" in df.columns else df
        if df.empty:
            continue
        df = df.sort_values(["pair", "date"]).reset_index(drop=True)
        df["year"] = pd.DatetimeIndex(df["date"]).year
        df["gp"] = df.groupby("pair")["pred"].transform(lambda s: gate_space(s, window, min_ev))
        if years is not None:
            df = df[df.year.isin(years)].reset_index(drop=True)
            if df.empty:
                continue
        runs[(meta["arm"], meta["tag"], meta["mcw"], meta["seed"])] = df
    return runs


def load_anchors(pairs: list[str], data_dir: str, cache: Path) -> pd.DataFrame:
    """`vol_rank_200` и `natr_14` на всех барах каждой пары (с кэшем в parquet)."""
    if cache.exists():
        return pd.read_parquet(cache)
    from feature_lab.core.pipeline import build_all_groups
    rows = []
    for pair in pairs:
        df = pd.read_feather(Path(data_dir) / f"{pair}_USDT_USDT-4h-futures.feather")
        df = df.set_index("date")
        df = df[~df.index.duplicated(keep="first")].sort_index()
        X, _ = build_all_groups(df, ["ma_geometry", "ma_geometry_ext", "ma_cross_context"])
        a = X[["ma_cross_context__vol_rank_200", "ma_cross_context__natr_14"]].copy()
        a.columns = ["vol_rank_200", "natr_14"]
        a["pair"] = pair
        rows.append(a.reset_index())
        print(f"  якоря {pair}: {len(a)} баров", flush=True)
    out = pd.concat(rows, ignore_index=True)
    out.to_parquet(cache, index=False)
    return out


# ─────────────────────────────────────────────────────────────────────────────
# Метрики
# ─────────────────────────────────────────────────────────────────────────────
def metrics_rows(key: tuple, df: pd.DataFrame) -> list[dict]:
    """AUC сырой и gate-space: pooled по парам и per-pair, по годам и на IS."""
    arm, tag, mcw, seed = key
    rows = []
    scopes = [(str(y), df[df.year == y]) for y in sorted(df.year.unique())]
    scopes.append(("IS", df[df.year.isin(IS_YEARS)]))
    for scope, g in scopes:
        if len(g) < 20:
            continue
        y = g["y_sl"].to_numpy(float)
        rows.append({"arm": arm, "tag": tag, "mcw": mcw, "seed": seed, "pair": "POOLED",
                     "scope": scope, "n": len(g), "sl_rate": round(float(np.nanmean(y)), 4),
                     "auc_raw": round(auc(y, g["pred"].to_numpy(float)), 4),
                     "auc_gate": round(auc(y, g["gp"].to_numpy(float)), 4)})
        for pair, gp_ in g.groupby("pair"):
            yy = gp_["y_sl"].to_numpy(float)
            rows.append({"arm": arm, "tag": tag, "mcw": mcw, "seed": seed, "pair": pair,
                         "scope": scope, "n": len(gp_), "sl_rate": round(float(np.nanmean(yy)), 4),
                         "auc_raw": round(auc(yy, gp_["pred"].to_numpy(float)), 4),
                         "auc_gate": round(auc(yy, gp_["gp"].to_numpy(float)), 4)})
    return rows


def bootstrap_diff(a: pd.DataFrame, b: pd.DataFrame, col: str, n_boot: int,
                   rng: np.random.Generator, scope: str) -> dict:
    """
    Парный bootstrap разности AUC (b − a) на общих событиях.

    Ресэмплируются события (одни и те же индексы для обеих конфигураций) — разность
    оценивается на одной выборке, поэтому шум сидов и выборки не смешиваются.
    """
    j = a.merge(b, on=["pair", "date"], suffixes=("_a", "_b"))
    if scope == "IS":
        j = j[j["year_a"].isin(IS_YEARS)]
    elif scope != "ALL":
        j = j[j["year_a"] == int(scope)]
    j = j[np.isfinite(j[f"{col}_a"]) & np.isfinite(j[f"{col}_b"])]
    if len(j) < 50:
        return {}
    y = j["y_sl_a"].to_numpy(float)
    va, vb = j[f"{col}_a"].to_numpy(float), j[f"{col}_b"].to_numpy(float)
    base = auc(y, vb) - auc(y, va)
    idx = np.arange(len(j))
    diffs = np.empty(n_boot)
    for i in range(n_boot):
        bi = rng.choice(idx, len(idx))
        diffs[i] = auc(y[bi], vb[bi]) - auc(y[bi], va[bi])
    return {"scope": scope, "n": len(j), "auc_a": round(auc(y, va), 4),
            "auc_b": round(auc(y, vb), 4), "delta": round(base, 4),
            "ci_lo": round(float(np.percentile(diffs, 2.5)), 4),
            "ci_hi": round(float(np.percentile(diffs, 97.5)), 4),
            "p_gt0": round(float((diffs > 0).mean()), 3)}


def anchor_rows(df: pd.DataFrame, anch: pd.DataFrame, window: int) -> list[dict]:
    """Якорь `vol_rank_200`: знак a priori и адаптивный, gate-space и сырой."""
    j = df.merge(anch, on=["pair", "date"], how="left")
    j = j.sort_values(["pair", "date"])
    # адаптивный знак: по прошлым `window` событиям пары — какая ориентация давала AUC > 0.5
    sign = np.ones(len(j))
    for pair, g in j.groupby("pair"):
        v, y = g["vol_rank_200"].to_numpy(float), g["y_sl"].to_numpy(float)
        s = np.ones(len(g))
        for i in range(len(g)):
            lo = max(0, i - window)
            yy, vv = y[lo:i], v[lo:i]
            ok = np.isfinite(yy) & np.isfinite(vv)
            if ok.sum() >= 30 and len(set(yy[ok].tolist())) > 1:
                s[i] = 1.0 if roc_auc_score(yy[ok], vv[ok]) >= 0.5 else -1.0
        sign[j.index.get_indexer(g.index)] = s
    j["vr_adapt"] = j["vol_rank_200"] * sign
    rows = []
    scopes = [(str(y), j[j.year == y]) for y in sorted(j.year.unique())]
    scopes.append(("IS", j[j.year.isin(IS_YEARS)]))
    for scope, g in scopes:
        if len(g) < 20:
            continue
        y = g["y_sl"].to_numpy(float)
        rows.append({"scope": scope, "n": len(g),
                     "anchor_apriori": round(auc(y, -g["vol_rank_200"].to_numpy(float)), 4),
                     "anchor_adaptive": round(auc(y, g["vr_adapt"].to_numpy(float)), 4),
                     "anchor_natr_apriori": round(auc(y, -g["natr_14"].to_numpy(float)), 4)})
    return rows


def money_rows(key: tuple, df: pd.DataFrame, anch: pd.DataFrame, qs: list[int],
               window: int, min_ev: int) -> list[dict]:
    """ΣR / PF_R / WR / n pooled по парам за IS: база, вето модели по q, правило vol_rank."""
    arm, tag, mcw, seed = key
    g = df[df.year.isin(IS_YEARS)].copy()
    if g.empty:
        return []
    rows = [{"arm": arm, "tag": tag, "mcw": mcw, "seed": seed, "gate": "base", "q": "",
             "n": len(g), "sumR": round(float(g.outcome_R.sum()), 2),
             "pf_r": round(pf_r(g.outcome_R.to_numpy(float)), 3),
             "wr": round(float((g.outcome_R > 0).mean()), 4),
             "maxdd_r": round(maxdd_r(g.sort_values("date").outcome_R.to_numpy(float)), 2)}]
    for q in qs:
        thr = df.groupby("pair")["pred"].transform(
            lambda s: s.rolling(window, min_periods=min_ev).quantile(q / 100.0).shift(1))
        sel = (df["pred"] < thr).fillna(False) & df.year.isin(IS_YEARS)
        r = df.loc[sel, "outcome_R"].to_numpy(float)
        r = r[np.isfinite(r)]
        rows.append({"arm": arm, "tag": tag, "mcw": mcw, "seed": seed, "gate": "model", "q": q,
                     "n": len(r), "sumR": round(float(r.sum()), 2), "pf_r": round(pf_r(r), 3),
                     "wr": round(float((r > 0).mean()) if len(r) else np.nan, 4),
                     "maxdd_r": round(maxdd_r(r), 2)})
    # правило без обучения: вето при vol_rank_200 < x
    j = g.merge(anch, on=["pair", "date"], how="left")
    for x in (0.1, 0.2, 0.3):
        r = j.loc[j.vol_rank_200 >= x, "outcome_R"].to_numpy(float)
        r = r[np.isfinite(r)]
        rows.append({"arm": arm, "tag": tag, "mcw": mcw, "seed": seed, "gate": f"vol_rank>={x}",
                     "q": "", "n": len(r), "sumR": round(float(r.sum()), 2),
                     "pf_r": round(pf_r(r), 3),
                     "wr": round(float((r > 0).mean()) if len(r) else np.nan, 4),
                     "maxdd_r": round(maxdd_r(r), 2)})
    return rows


def fi_concordance(fi: pd.DataFrame, drop: list[str], years: tuple[int, ...] = IS_YEARS) -> dict:
    """ρ рангов важности между парами (Spearman / Kendall / взвешенный τ) и Жаккар наборов."""
    f = fi.copy()
    f["year"] = pd.DatetimeIndex(f["test_start"]).year
    f = f[f.year.isin(years)]
    if drop:
        f = f[~f.feature.isin(drop)]
    f = f[f.pair != "STACK"]
    if f.empty:
        return {}
    piv = f.groupby(["pair", "window_id", "feature"]).gain.sum().unstack("feature").fillna(0.0)
    R = piv.rank(axis=1, ascending=False).groupby(level="pair").mean()
    pairs = R.index.tolist()
    sp, kd, wt, jac = [], [], [], []
    for i in range(len(pairs)):
        for k in range(i + 1, len(pairs)):
            a, b = R.iloc[i].to_numpy(float), R.iloc[k].to_numpy(float)
            sp.append(spearmanr(a, b).correlation)
            kd.append(kendalltau(a, b).correlation)
            wt.append(weightedtau(-a, -b).correlation)
            ta = set(R.columns[np.argsort(a)[:10]])
            tb = set(R.columns[np.argsort(b)[:10]])
            jac.append(len(ta & tb) / len(ta | tb))
    return {"n_pairs": len(pairs), "n_features": R.shape[1],
            "spearman": round(float(np.median(sp)), 4),
            "kendall": round(float(np.median(kd)), 4),
            "wkendall": round(float(np.median(wt)), 4),
            "jaccard_top10": round(float(np.median(jac)), 4),
            "spearman_min": round(float(np.min(sp)), 4),
            "spearman_max": round(float(np.max(sp)), 4)}


# ─────────────────────────────────────────────────────────────────────────────
def main() -> None:
    ap = argparse.ArgumentParser(description="Единые метрики прогонов стенда (§10.2 п.7)")
    ap.add_argument("--dir", required=True)
    ap.add_argument("--pairs", default="XLM,XRP,ATOM,AVAX,DOGE,BAND,FIL,SOL,LINK")
    ap.add_argument("--data-dir", dest="data_dir",
                    default="/home/dev/trade/user-data-ai/data/binance/futures")
    ap.add_argument("--pred-window", dest="pred_window", type=int, default=50)
    ap.add_argument("--pred-min", dest="pred_min", type=int, default=15)
    ap.add_argument("--anchor-window", dest="anchor_window", type=int, default=100)
    ap.add_argument("--q", default="60,70,80")
    ap.add_argument("--n-boot", dest="n_boot", type=int, default=1000)
    ap.add_argument("--compare", action="append", default=[],
                    help="'arm:tag|arm:tag' — пара конфигураций для парного bootstrap")
    ap.add_argument("--anchor-compare", dest="anchor_compare", action="append", default=[],
                    help="'arm:tag' — парный bootstrap конфигурации против якоря `vol_rank_200` "
                         "(знак a priori, gate-space; правило R12 §14.3)")
    ap.add_argument("--fi-drop", dest="fi_drop", default="ma_geometry__dist_abs")
    ap.add_argument("--out-prefix", dest="out_prefix", default="audit")
    ap.add_argument("--years", default="2023,2024,2025",
                    help="годы выборки; scope 'IS' = их объединение. §14.3: С4 — '2023,2024', "
                         "С6 — '2025,2026' (удержанные годы открываются один раз)")
    args = ap.parse_args()

    d = Path(args.dir)
    pairs = [p.strip() for p in args.pairs.split(",") if p.strip()]
    qs = [int(x) for x in args.q.split(",")]
    rng = np.random.default_rng(12345)

    global IS_YEARS
    IS_YEARS = tuple(int(x) for x in args.years.split(",") if x.strip())

    print(f"каталог {d} | годы выборки {IS_YEARS}")
    runs = load_runs(d, args.pred_window, args.pred_min, IS_YEARS)
    print(f"прогонов: {len(runs)}")
    for k in sorted(runs):
        print(f"  {k}: {len(runs[k])} предсказаний, годы "
              f"{sorted(runs[k].year.unique().tolist())}")
    if not runs:
        raise SystemExit("нет preds_*.parquet")

    anch = load_anchors(pairs, args.data_dir, d / "_anchors_cache.parquet")

    # 1) метрики
    rows = []
    for k, df in runs.items():
        rows += metrics_rows(k, df)
    m = pd.DataFrame(rows)
    m.to_csv(d / f"{args.out_prefix}_metrics.csv", index=False)
    print(f"\n{args.out_prefix}_metrics.csv: {len(m)} строк")

    pooled = m[(m.pair == "POOLED")]
    agg = (pooled.groupby(["arm", "tag", "mcw", "scope"])
           .agg(n=("n", "first"), auc_raw=("auc_raw", "mean"), auc_gate=("auc_gate", "mean"),
                sd_gate=("auc_gate", "std"), seeds=("seed", "nunique")).round(4).reset_index())
    agg.to_csv(d / f"{args.out_prefix}_pooled.csv", index=False)
    print("\nPOOLED (среднее по сидам):")
    print(agg.to_string(index=False))

    # 2) якоря
    ar = []
    ref_key = sorted(runs)[0]
    for r in anchor_rows(runs[ref_key], anch, args.anchor_window):
        ar.append(r)
    adf = pd.DataFrame(ar)
    adf.to_csv(d / f"{args.out_prefix}_anchor.csv", index=False)
    print("\nЯкорь (события референсного прогона):")
    print(adf.to_string(index=False))

    # 3) деньги
    mr = []
    for k, df in runs.items():
        mr += money_rows(k, df, anch, qs, args.pred_window, args.pred_min)
    mdf = pd.DataFrame(mr)
    mdf.to_csv(d / f"{args.out_prefix}_money.csv", index=False)
    print("\nДеньги (IS, pooled по парам, среднее по сидам):")
    print(mdf.groupby(["arm", "tag", "gate", "q"])
          .agg(n=("n", "mean"), sumR=("sumR", "mean"), sd=("sumR", "std"),
               pf=("pf_r", "mean")).round(2).to_string())

    # 4) парный bootstrap
    br = []
    for spec in args.compare:
        a_spec, b_spec = spec.split("|")
        a_arm, a_tag = (a_spec.split(":") + [""])[:2]
        b_arm, b_tag = (b_spec.split(":") + [""])[:2]
        seeds = sorted({k[3] for k in runs if k[0] == a_arm and k[1] == a_tag}
                       & {k[3] for k in runs if k[0] == b_arm and k[1] == b_tag})
        for seed in seeds:
            ka = [k for k in runs if k[0] == a_arm and k[1] == a_tag and k[3] == seed][0]
            kb = [k for k in runs if k[0] == b_arm and k[1] == b_tag and k[3] == seed][0]
            for scope in ["IS"] + [str(y) for y in IS_YEARS]:
                res = bootstrap_diff(runs[ka], runs[kb], "gp", args.n_boot, rng, scope)
                if res:
                    br.append({"compare": spec, "seed": seed, **res})
    # R12: конфигурация против якоря `vol_rank_200` (знак a priori), тоже в gate-space
    for spec in args.anchor_compare:
        arm, tag = (spec.split(":") + [""])[:2]
        for k in sorted(k for k in runs if k[0] == arm and k[1] == tag):
            df = runs[k]
            a = df[["pair", "date", "y_sl", "year"]].merge(anch, on=["pair", "date"], how="left")
            a["pred"] = -a["vol_rank_200"]
            a["gp"] = a.groupby("pair")["pred"].transform(
                lambda s: gate_space(s, args.pred_window, args.pred_min))
            for scope in ["IS"] + [str(y) for y in IS_YEARS]:
                res = bootstrap_diff(a, df, "gp", args.n_boot, rng, scope)
                if res:
                    br.append({"compare": f"anchor|{spec}", "seed": k[3], **res})
    if br:
        bdf = pd.DataFrame(br)
        bdf.to_csv(d / f"{args.out_prefix}_bootstrap.csv", index=False)
        print("\nПарный bootstrap (gate-space, b − a):")
        print(bdf.to_string(index=False))

    # 5) важность
    fr = []
    for f in sorted(d.glob("fi_*.csv")):
        parts = f.stem.split("_")
        if not any(x.startswith("s") and x[1:].isdigit() for x in parts[1:]):
            continue                      # служебные fi_concordance / fi_ranks
        meta = parse_name(Path(f.name.replace("fi_", "preds_").replace(".csv", ".parquet")))
        fi = pd.read_csv(f)
        if "head" in fi.columns:
            fi = fi[fi["head"] == "sl"]
        for label, drop in (("all", []), ("no_dist_abs", args.fi_drop.split(","))):
            c = fi_concordance(fi, drop, IS_YEARS)
            if c:
                fr.append({**meta, "variant": label, **c})
    if fr:
        fdf = pd.DataFrame(fr)
        fdf.to_csv(d / f"{args.out_prefix}_fi_rho.csv", index=False)
        print("\nСогласованность важности между парами:")
        print(fdf.to_string(index=False))

    # 6) обучение: разрыв «обучение − OOS» (§13.2 / §14 R8) из fit_*.csv
    tr = []
    for f in sorted(d.glob("fit_*.csv")):
        meta = parse_name(Path(f.name.replace("fit_", "preds_").replace(".csv", ".parquet")))
        ft = pd.read_csv(f)
        if "head" in ft.columns:
            ft = ft[ft["head"] == "sl"]
        if ft.empty:
            continue
        row = {**meta, "n_fits": len(ft), "rows_med": float(ft.n_rows.median()),
               "trees_med": float(ft.n_trees.median()), "mcw_med": float(ft.mcw_used.median()),
               "train_auc": round(float(ft.train_auc.mean()), 4)}
        if "es_used" in ft.columns:
            row["es_share"] = round(float(ft.es_used.mean()), 3)
        g = pooled[(pooled.arm == meta["arm"]) & (pooled.tag == meta["tag"])
                   & (pooled.seed == meta["seed"]) & (pooled.scope == "IS")]
        if len(g):
            row["oos_gate_IS"] = float(g.auc_gate.iloc[0])
            row["gap"] = round(row["train_auc"] - row["oos_gate_IS"], 4)
        tr.append(row)
    if tr:
        tdf = pd.DataFrame(tr)
        tdf.to_csv(d / f"{args.out_prefix}_fit.csv", index=False)
        print("\nОбучение: разрыв train − OOS (IS, gate-space):")
        print(tdf.to_string(index=False))

    print(f"\nготово: {args.out_prefix}_*.csv в {d}")


if __name__ == "__main__":
    main()
