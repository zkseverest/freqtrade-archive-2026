"""
Копия `gc_tree.py` (фабрика Grid_1h4h_P5, блок H (9), бриф §2.3, 26.10.2026) = `gs_tree.py` части 4 + признаки сделок части 5 (gk30, gk8, btc24, wk_dir, vtr_reg, vtr_cls — колонки
стенда `gc_stand.py`); деревья на шорт-сделках 4h: --side short --min-leaf 60. Логика без изменений.

Grid 1h / 4h, часть 4, блок T (бриф `agent/factory/briefs/Grid_1h4h_P4_2026-10.md` §2.5): анализ деревом — важности признаков и интеракции → правила с явными порогами (без ML-гейта).
Выборка: сделки двусторонней опоры (цепочка «обе стороны» стенда `gs_stand.py`, колонки GRID_P4_COLS), отдельно по сторонам; признаки на сигнальном баре (open − 1 бар ТФ):
кэш Feature Lab части 1 (runs/grid_1h4h/ml_ws/.../out/ml_h/<ТФ>/cache_<ТФ>/<пара>.feather; без y_ / m_ / ref_ / a_) + метрики части 4 из сделки (va_w, vol_*, poc_drift, g_w,
vol_rank, atrp_bar, ema200d, htf_*, fund_rate, флаги паттернов, dev_atr).
Цели: R — P&L сделки к риску первой ноги (300 × |p0 − стоп| / p0); stop — выход по стопу; mfe — MFE в ATR; brk48 — закрытие вне области за 48 ч.
Шаг 1 (важности): MI по каждому году 2022–2024 (ранг; «лет в топ-30»), MI на 2022–2024, пермутационная важность мелкого LightGBM (обучение 2022–2024, падение качества на
hold-out 2025: Спирмен для R / mfe, AUC для stop / brk48), топ-20.
Шаг 2 (интеракции, цель R): деревья глубины 2 на парах и глубины 3 на тройках из топ-K признаков (обучение 2022–2024, лист ≥ 150 сделок); лист = правило «И» с порогами; у листа —
N и PF по годам 2022–2025 (2025 — hold-out), PF на 10 / 26 парах, ориентиры (PF мин 2022–2024 > 0.9, ср > 1.25); контроль — те же деревья на перемешанной внутри года цели
(20 розыгрышей): p95 PF листьев (2022–2024, ср) — лист выше p95 → «выше контроля».
Выход: out/<out>.md / _imp.csv / _leaves.csv.
    bash runs/grid_1h4h_p4/run_py.sh analytics/runs/grid_range/gs_tree.py --run s_1a:0 --tf 1h --side long --out s_7/t_F1a_long
"""
from __future__ import annotations

import argparse
import itertools
import os
import sys
import warnings
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
BASE = "/home/dev/trade/analytics/runs/grid_range"
ML = "/home/dev/trade/runs/grid_1h4h/ml_ws/analytics/runs/grid_range/out/ml_h"
TRAIN = [2022, 2023, 2024]
HOLD = 2025
P10 = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()
P4F = ["va_w", "vol_rel", "vol_rel30", "vol_conc", "vol_ent", "vol_slope", "vol_tz", "poc_drift", "vol_edge", "g_w", "vol_rank", "atrp_bar", "ema200d",
       "htf_dist", "htf_state", "fund_rate", "p_pin", "p_ppr", "p_ob", "p_eng", "p_tb", "p_ib", "p_fb", "p_h4pin", "dev_atr",
       "gk30", "gk8", "btc24", "wk_dir", "vtr_reg", "vtr_cls", "vtr_q",            # часть 5: GK, ход BTC за 24 ч, знак недели, тренд объёма области
       "xr_MAJ50", "xr_BTC50", "xr_OWN50"]                                        # блок X: ранги σ 50 ч MAJ / BTC / самой пары (флаг «мажоры во флэте»)
TFH = {"1h": 1, "4h": 4}


def pf(x: np.ndarray) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else (float("inf") if g > 0 else float("nan"))


def load(run: str, node: int, tf: str, side: str) -> Tuple[pd.DataFrame, List[str]]:
    t = pd.read_feather(os.path.join(BASE, "out", run, "trades.feather"))
    t = t[(t["node"] == node) & t["year"].between(2022, 2026)].copy()
    if side != "both":
        t = t[t["side"] == (1 if side == "long" else -1)]
    t["open"] = pd.to_datetime(t["open"], utc=True)
    t["sig"] = t["open"] - pd.Timedelta(hours=TFH[tf])
    risk = 300.0 * (t["p0"] - t["stop"]).abs() / t["p0"]
    t["R"] = t["pnl"] / risk.replace(0, np.nan)
    t["stop_f"] = (t["reason"] == "stop").astype(int)
    t["mfe"] = t["mfe_atr"]
    t["brk48"] = (t["o_brk48"] != 0).astype(int)
    t["poc_drift"] = t["poc_drift"].abs()
    parts = []
    feats: List[str] = []
    for pair, g in t.groupby("pair"):
        path = os.path.join(ML, tf, f"cache_{tf}", f"{pair}.feather")
        if not os.path.exists(path):
            continue
        c = pd.read_feather(path)
        c["date"] = pd.to_datetime(c["date"], utc=True)
        keep = [x for x in c.columns if x != "date" and not x.startswith(("y_", "m_", "ref_", "a_"))]
        if not feats:
            feats = keep
        c = c[["date"] + [x for x in feats if x in c.columns]].set_index("date")
        m = g.join(c, on="sig", how="left", rsuffix="_c")
        parts.append(m)
    d = pd.concat(parts, ignore_index=True)
    cols = [x for x in feats if x in d.columns] + [x for x in P4F if x in d.columns]
    ok = [x for x in cols if d[x].notna().mean() > 0.7 and d[x].nunique() > 2]
    return d, ok


def mi_rank(X: pd.DataFrame, y: np.ndarray, cls: bool) -> pd.Series:
    from sklearn.feature_selection import mutual_info_classif, mutual_info_regression
    Xf = X.fillna(X.median())
    f = mutual_info_classif if cls else mutual_info_regression
    return pd.Series(f(Xf.values, y, random_state=42, n_neighbors=5), index=X.columns)


def perm_holdout(Xtr: pd.DataFrame, ytr: np.ndarray, Xho: pd.DataFrame, yho: np.ndarray, cls: bool) -> Tuple[pd.Series, float]:
    import lightgbm as lgb
    from scipy.stats import spearmanr
    from sklearn.metrics import roc_auc_score
    p = dict(n_estimators=200, learning_rate=0.05, max_depth=3, num_leaves=7, min_child_samples=50, subsample=0.8, subsample_freq=1, colsample_bytree=0.5,
             random_state=42, verbose=-1)
    m = lgb.LGBMClassifier(**p) if cls else lgb.LGBMRegressor(**p)
    m.fit(Xtr, ytr)

    def score(X: pd.DataFrame) -> float:
        if cls:
            return float(roc_auc_score(yho, m.predict_proba(X)[:, 1])) if len(np.unique(yho)) > 1 else float("nan")
        return float(spearmanr(m.predict(X), yho).correlation)
    base = score(Xho)
    rng = np.random.default_rng(42)
    drops = {}
    for col in Xho.columns:
        s = []
        for _ in range(3):
            Xp = Xho.copy()
            Xp[col] = rng.permutation(Xp[col].values)
            s.append(base - score(Xp))
        drops[col] = float(np.mean(s))
    return pd.Series(drops), base


def leaves(tree, feats: List[str]) -> List[Tuple[int, str, List[Tuple[str, str, float]]]]:
    """Листья дерева sklearn: (id, текст правила, условия [(признак, «<=» | «>», порог)])."""
    t = tree.tree_
    out = []

    def rec(node: int, conds: List[Tuple[str, str, float]]) -> None:
        if t.children_left[node] == -1:
            out.append((node, " И ".join(f"{f} {op} {thr:.4g}" for f, op, thr in conds), list(conds)))
            return
        f, thr = feats[t.feature[node]], float(t.threshold[node])
        rec(t.children_left[node], conds + [(f, "<=", thr)])
        rec(t.children_right[node], conds + [(f, ">", thr)])
    rec(0, [])
    return out


def rule_mask(d: pd.DataFrame, conds: List[Tuple[str, str, float]]) -> np.ndarray:
    m = np.ones(len(d), dtype=bool)
    for f, op, thr in conds:
        v = d[f].values.astype(float)
        with np.errstate(invalid="ignore"):
            m &= (v <= thr) if op == "<=" else (v > thr)
    return m


def tree_leaves(d: pd.DataFrame, combos: List[Tuple[str, ...]], y: np.ndarray, tr: np.ndarray, min_leaf: int) -> List[Dict]:
    from sklearn.tree import DecisionTreeRegressor
    res = []
    for combo in combos:
        X = d.loc[tr, list(combo)]
        med = X.median()
        Xf = X.fillna(med)
        dt = DecisionTreeRegressor(max_depth=2 if len(combo) == 2 else 3, min_samples_leaf=min_leaf, random_state=42)
        dt.fit(Xf.values, y[tr])
        for _, txt, conds in leaves(dt, list(combo)):
            res.append({"combo": "+".join(combo), "rule": txt, "conds": conds})
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True, help="run:node — опора (цепочка «обе стороны»)")
    ap.add_argument("--tf", required=True)
    ap.add_argument("--side", default="long", choices=["long", "short", "both"])
    ap.add_argument("--k", type=int, default=8)
    ap.add_argument("--min-leaf", type=int, default=150)
    ap.add_argument("--shuffles", type=int, default=20)
    ap.add_argument("--out", required=True)
    ap.add_argument("--title", default="")
    a = ap.parse_args()
    run, node = a.run.split(":")
    d, feats = load(run, int(node), a.tf, a.side)
    yr = d["year"].values
    tr = np.isin(yr, TRAIN)
    ho = yr == HOLD
    L = [f"# {a.title or a.out}", "", f"Опора {a.run} ({a.tf}), сторона {a.side}: сделок 2022–2024 {int(tr.sum())}, hold-out 2025 {int(ho.sum())}, 2026 {int((yr == 2026).sum())}; "
         f"признаков {len(feats)} (кэш Feature Lab части 1 + метрики части 4).", ""]
    imp_rows = []
    rank_all: Dict[str, List[float]] = {f: [] for f in feats}
    for tgt, cls in (("R", False), ("stop_f", True), ("mfe", False), ("brk48", True)):
        y = d[tgt].values.astype(float)
        okr = np.isfinite(y)
        X = d[feats]
        if cls and (min(y[tr & okr].sum(), (1 - y[tr & okr]).sum()) < 30 or min(y[ho & okr].sum(), (1 - y[ho & okr]).sum()) < 10):
            L += [f"## Шаг 1 — цель {tgt}: пропущена (мало исходов одного класса: обучение {int(y[tr & okr].sum())} / {int((tr & okr).sum())}, "
                  f"hold-out {int(y[ho & okr].sum())} / {int((ho & okr).sum())})", ""]
            continue
        yrs_top = pd.Series(0, index=feats)
        for y0 in TRAIN:
            mm = (yr == y0) & okr
            if mm.sum() < 100:
                continue
            r = mi_rank(X[mm], y[mm].astype(int) if cls else y[mm], cls)
            yrs_top[r.sort_values(ascending=False).index[:30]] += 1
        mtr = tr & okr
        mi = mi_rank(X[mtr], y[mtr].astype(int) if cls else y[mtr], cls)
        drop, base = perm_holdout(X[mtr], y[mtr].astype(int) if cls else y[mtr], X[ho & okr], y[ho & okr].astype(int) if cls else y[ho & okr], cls)
        imp = pd.DataFrame({"mi": mi, "years_top30": yrs_top, "perm_drop": drop})
        imp["score"] = imp["mi"].rank(ascending=False) + imp["perm_drop"].rank(ascending=False) - 10 * imp["years_top30"]
        imp = imp.sort_values("score")
        for f, row in imp.iterrows():
            imp_rows.append({"target": tgt, "feature": f, **row.to_dict(), "holdout_base": base})
        for i, f in enumerate(imp.index):
            rank_all[f].append(i)
        L += [f"## Шаг 1 — важности, цель {tgt} (качество модели на hold-out 2025: {'AUC' if cls else 'Спирмен'} {base:.3f})", "",
              "| признак | MI 2022–24 | лет в топ-30 MI (из 3) | падение на hold-out при перестановке |", "|---|---:|---:|---:|"]
        for f, row in imp.head(20).iterrows():
            L.append(f"| {f} | {row['mi']:.4f} | {int(row['years_top30'])} | {row['perm_drop']:+.4f} |")
        L.append("")
    pd.DataFrame(imp_rows).to_csv(os.path.join(BASE, "out", a.out + "_imp.csv"), index=False)
    # шаг 2: топ-K по средней позиции во всех целях (R — дважды: деньги)
    avg = {f: (np.mean(v) + (v[0] if v else 1e9)) / 2 for f, v in rank_all.items() if v}
    top = [f for f, _ in sorted(avg.items(), key=lambda x: x[1])[:a.k]]
    y = d["R"].values.astype(float)
    okr = np.isfinite(y)
    d = d[okr].reset_index(drop=True)
    y, yr = y[okr], d["year"].values
    tr = np.isin(yr, TRAIN)
    combos = list(itertools.combinations(top, 2)) + list(itertools.combinations(top[:6], 3))
    real = tree_leaves(d, combos, y, tr, a.min_leaf)
    pnl = d["pnl"].values
    pairs = d["pair"].values
    rows = []
    for lf in real:
        m = rule_mask(d, lf["conds"])
        r = {"combo": lf["combo"], "rule": lf["rule"], "N_tr": int((m & tr).sum())}
        for y0 in TRAIN + [HOLD, 2026]:
            mm = m & (yr == y0)
            r[f"N{y0}"], r[f"PF{y0}"] = int(mm.sum()), pf(pnl[mm])
        r["PF_tr_avg"] = float(np.nanmean([min(r[f"PF{y0}"], 10.0) for y0 in TRAIN]))
        r["PF_tr_min"] = float(np.nanmin([r[f"PF{y0}"] for y0 in TRAIN]))
        for nm, sub in (("10", np.isin(pairs, P10)), ("26", ~np.isin(pairs, P10))):
            r[f"PF{nm}"] = pf(pnl[m & tr & sub])
        r["orient"] = bool(r["PF_tr_min"] > 0.9 and r["PF_tr_avg"] > 1.25)
        r["S_tr"] = float(pnl[m & tr].sum())
        r["R_tr"] = float(np.nanmean(y[m & tr])) if (m & tr).any() else float("nan")
        r["share_tr"] = float((m & tr).sum() / max(1, tr.sum()))
        rows.append(r)
    R = pd.DataFrame(rows).drop_duplicates("rule")
    rng = np.random.default_rng(7)
    sh_best = []
    for _ in range(a.shuffles):
        ys = y.copy()
        for y0 in TRAIN:
            idx = np.flatnonzero(yr == y0)
            ys[idx] = ys[idx][rng.permutation(len(idx))]
        fake = tree_leaves(d, combos, ys, tr, a.min_leaf)
        vals = []
        for lf in fake:
            m = rule_mask(d, lf["conds"])
            vals.append(np.nanmean([min(pf(pnl[m & (yr == y0)]), 10.0) for y0 in TRAIN]))
        sh_best.append(np.nanpercentile(vals, 95) if vals else np.nan)
    p95 = float(np.nanmedian(sh_best)) if sh_best else float("nan")
    R["above_ctrl"] = R["PF_tr_avg"] > p95
    base_pf = {y0: pf(pnl[yr == y0]) for y0 in TRAIN + [HOLD, 2026]}
    R = R.sort_values(["orient", "PF_tr_avg"], ascending=[False, False])
    R.to_csv(os.path.join(BASE, "out", a.out + "_leaves.csv"), index=False)
    L += [f"## Шаг 2 — интеракции (цель R; топ-{a.k}: {', '.join(top)})", "",
          f"Деревья глубины 2 (пары) и 3 (тройки из топ-6), лист ≥ {a.min_leaf} сделок обучения; всего листьев {len(R)}; контроль — p95 PF ср листьев на перемешанной цели "
          f"(медиана по {a.shuffles} розыгрышам) = **{p95:.2f}**. Опора: PF {' / '.join(f'{base_pf[y0]:.2f}' for y0 in TRAIN)} (2022–24), 2025 {base_pf[HOLD]:.2f}, 2026 {base_pf[2026]:.2f}.", "",
          f"Опора 2022–24: Σ {float(pnl[tr].sum()):+.0f}, средний R {float(np.nanmean(y[tr])):+.3f}. PF в таблице ограничен 10 при усреднении (годы без убытков).", "",
          "| правило (лист) | N обуч. (доля) | Σ обуч. | ср. R | PF 22 / 23 / 24 | ср / мин | 2025 (N) | 2026 | PF 10 / 26 | ориент. | выше контроля |",
          "|---|---:|---:|---:|---|---|---|---|---|---|---|"]
    for _, r in R.head(25).iterrows():
        L.append(f"| {r['rule']} | {r['N_tr']} ({100 * r['share_tr']:.0f} %) | {r['S_tr']:+.0f} | {r['R_tr']:+.3f} | {r['PF2022']:.2f} / {r['PF2023']:.2f} / {r['PF2024']:.2f} | "
                 f"{r['PF_tr_avg']:.2f} / {r['PF_tr_min']:.2f} | {r['PF2025']:.2f} ({r['N2025']}) | {r['PF2026']:.2f} | {r['PF10']:.2f} / {r['PF26']:.2f} | "
                 f"{'✓' if r['orient'] else '✗'} | {'✓' if r['above_ctrl'] else '✗'} |")
    n_ok = int((R["orient"] & R["above_ctrl"] & (R["PF2025"] > 1.0) & (R["N2025"] >= 30)).sum())
    L += ["", f"Листьев с ориентирами И выше контроля И PF 2025 > 1 (≥ 30 сделок): **{n_ok}** из {len(R)}."]
    os.makedirs(os.path.dirname(os.path.join(BASE, "out", a.out)), exist_ok=True)
    with open(os.path.join(BASE, "out", a.out + ".md"), "w") as f:
        f.write("\n".join(L) + "\n")
    print(f"готово: out/{a.out}.md (листьев {len(R)}, прошедших {n_ok}, контроль p95 {p95:.2f})")


if __name__ == "__main__":
    main()
