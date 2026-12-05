"""
Grid 1h, часть 7, блок F (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.2): отбор признаков ЗАНОВО под каждую голову-кандидата (#47 — та же метка, что у гейта) на сетапах
опоры (обе стороны; признак `side` в набор добавляется всегда). Отбор — `feature_lab.core.pipeline.run_selection` (качество → дубликаты |ρ| ≥ 0.95 → MI топ-60 → пермутации XGBoost →
топ-25 → VIF), окно 2022-01 … 2025-01 (минус purge 98 ч), hold-out 2025 — IC Спирмена модели ботов (`mr_pool.TRAIN_PARAMS`, сид 42) на сетапах 2025 по сторонам против пола
(3 перемешивания метки, p95). Варианты: «с VIF-отсевом» (VIF > 10 итеративно) и «без»; размер набора {10, 15, 25} (первые N по рангу пермутаций); абляция новых групп —
пул без ix_*, без ga_*, без обеих (набор 15 с VIF-отсевом) — Δ IC hold-out; доля новых групп в топ-15. FI по парам (`feedback_fi_per_pair`): модель 2022–2024 на наборе 15,
пермутационная важность (падение IC) на строках каждой пары 2024–2025 (тест walk-forward: 2024 — обучение 2022–2023, 2025 — 2022–2024) → матрица «признак в топ-5 у N пар».
Выход: `out/e_2/sel_<car>/<голова>.json`, наборы `out/e_2/sets_<car>.json` (имена P<N> / P<N>nv / P15_noix / P15_noga / P15_nonew), сводка `out/e_2/select_<car>.md`.
    CPUS=4 MEM=3g FL_N_JOBS=4 bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_select.py --car f1a --heads contx mae200_p80 …
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ge_pool as gp  # noqa: E402
from analytics.signals import mr_pool  # noqa: E402

BASE = gp.BASE
SEL_CFG = {"max_nan_ratio": 0.3, "corr_threshold": 0.95, "mi_top_n": 60, "perm_repeats": 5, "perm_splits": 3, "perm_min_samples": 300,
           "final_top_n": 25, "vif_filter": True, "vif_threshold": 10.0, "vif_min_features": 4, "compute_vif": True}
SEL0, SEL1, HOLD1 = "2022-01-01", "2025-01-01", "2026-01-01"
PURGE_NS = gp.PURGE_BARS * 3600 * 10 ** 9
NEW = ("ix_", "ga_", "gk_8", "xr_")
# признаки состояния цепочки ДРУГОГО носителя (k6t части 1: открытые позиции, стопы пар за 24 ч, доля пар в сетапе) — в боте их не воспроизвести без симуляции цепочки
# k6t по 36 парам; правило брифа §0 п. 2 «модель в стенде = модель в боте» → в пул отбора не входят (в скрине S3 — входят, это только скрин)
CHAIN_DEP = ("mk__open_pos", "mk__stops24", "mk__br_setup")
# цикл 2 (бриф §2.6 п. 2): пул без общерыночных ix_* / xr_* — `ge_pool.pool2` (одна точка истины для скрина и отбора); наборы Q<N> (--pool2)
IX_PAIR = gp.IX_PAIR
pool2 = gp.pool2


def frame(blocks: List[Dict], feats: List[str], head: str) -> pd.DataFrame:
    rows = []
    for b in blocks:
        d = pd.DataFrame(b["X"], columns=feats)
        d["_T"] = b["T"]
        d["_pair"] = b["pair"]
        d["_y"] = b["Y"][head]
        rows.append(d)
    return pd.concat(rows, ignore_index=True)


def fit_pred(tr: pd.DataFrame, te: pd.DataFrame, feats: List[str], y: np.ndarray, seed: int, threads: int) -> np.ndarray:
    from xgboost import XGBRegressor
    params = dict(mr_pool.TRAIN_PARAMS)
    params.update(n_jobs=threads, random_state=seed)
    m = XGBRegressor(**params)
    m.fit(tr[feats].to_numpy(dtype=np.float32), y)
    return m.predict(te[feats].to_numpy(dtype=np.float32)).astype(np.float64)


def holdout(df: pd.DataFrame, feats: List[str], threads: int) -> Dict:
    """IC 2025 по сторонам (обучение 2022-01 … 2025-01 − purge) против пола (3 перемешивания, p95)."""
    t1 = pd.Timestamp(SEL1, tz="UTC").value
    tr = df[(df["_T"] >= pd.Timestamp(SEL0, tz="UTC").value) & (df["_T"] < t1 - PURGE_NS) & df["_y"].notna()]
    te = df[(df["_T"] >= t1) & (df["_T"] < pd.Timestamp(HOLD1, tz="UTC").value) & df["_y"].notna()]
    tr = tr[np.isfinite(tr[feats].to_numpy(dtype=float)).all(axis=1)]
    te = te[np.isfinite(te[feats].to_numpy(dtype=float)).all(axis=1)]
    if len(tr) < mr_pool.MIN_TRAIN_ROWS or len(te) < 50:
        return {"n_tr": int(len(tr)), "n_te": int(len(te))}
    p = fit_pred(tr, te, feats, tr["_y"].to_numpy(dtype=np.float32), 42, threads)
    side = te["side"].to_numpy()
    yte = te["_y"].to_numpy(dtype=float)
    out = {"n_tr": int(len(tr)), "n_te": int(len(te))}
    fl = {k: [] for k in ("B", "L", "S")}
    for s in (1, 2, 3):
        ysh = tr["_y"].to_numpy(dtype=np.float32).copy()
        np.random.default_rng(100 + s).shuffle(ysh)
        ps = fit_pred(tr, te, feats, ysh, 42, threads)
        for k, m in (("B", side != 0), ("L", side == 1), ("S", side == -1)):
            fl[k].append(gp.spearman(ps[m], yte[m]))
    for k, m in (("B", side != 0), ("L", side == 1), ("S", side == -1)):
        out[f"ic_{k}"] = gp.spearman(p[m], yte[m])
        v = [x for x in fl[k] if np.isfinite(x)]
        out[f"floor_{k}"] = float(np.percentile(v, 95)) if v else float("nan")
    return out


def select(df: pd.DataFrame, pool: List[str], vif: bool) -> Dict:
    from feature_lab.core.pipeline import run_selection
    t1 = pd.Timestamp(SEL1, tz="UTC").value
    sel = df[(df["_T"] >= pd.Timestamp(SEL0, tz="UTC").value) & (df["_T"] < t1 - PURGE_NS) & df["_y"].notna()]
    cand = [f for f in pool if f != "side"]
    cfg = dict(SEL_CFG, vif_filter=vif)
    st = run_selection(sel[cand].reset_index(drop=True), sel["_y"].reset_index(drop=True), cfg)
    final = list(st.get("final_features", []))
    perm = st.get("perm_scores", {})
    order = [f for f, _ in sorted(((f, perm.get(f, 0.0)) for f in final), key=lambda kv: -kv[1])]
    return {"final": order, "perm": {f: float(perm.get(f, np.nan)) for f in order}, "vif": {k: float(v) for k, v in st.get("vif", {}).items()},
            "vif_dropped": list(st.get("vif_dropped", [])), "after_corr": len(st.get("after_corr", [])), "dropped_corr": len(st.get("dropped_corr", [])),
            "rows": int(len(sel))}


def fi_pairs(df: pd.DataFrame, feats: List[str], threads: int, top: int = 5) -> Dict:
    """Пермутационная важность (падение IC) по парам на тестовых строках 2024 / 2025 walk-forward (модель года — на годах до него)."""
    rng = np.random.default_rng(7)
    res: Dict[str, Dict[str, float]] = {}
    for y0, y1 in (("2022-01-01", "2024-01-01"), ("2022-01-01", "2025-01-01")):
        t1 = pd.Timestamp(y1, tz="UTC").value
        tr = df[(df["_T"] >= pd.Timestamp(y0, tz="UTC").value) & (df["_T"] < t1 - PURGE_NS) & df["_y"].notna()]
        te = df[(df["_T"] >= t1) & (df["_T"] < t1 + 365 * mr_pool.DAY_NS) & df["_y"].notna()]
        tr = tr[np.isfinite(tr[feats].to_numpy(dtype=float)).all(axis=1)]
        te = te[np.isfinite(te[feats].to_numpy(dtype=float)).all(axis=1)]
        if len(tr) < mr_pool.MIN_TRAIN_ROWS:
            continue
        from xgboost import XGBRegressor
        params = dict(mr_pool.TRAIN_PARAMS)
        params.update(n_jobs=threads, random_state=42)
        m = XGBRegressor(**params)
        m.fit(tr[feats].to_numpy(dtype=np.float32), tr["_y"].to_numpy(dtype=np.float32))
        for p, g in te.groupby("_pair"):
            if len(g) < 10:
                continue
            X = g[feats].to_numpy(dtype=np.float32)
            y = g["_y"].to_numpy(dtype=float)
            base = gp.spearman(m.predict(X).astype(float), y)
            if not np.isfinite(base):
                continue
            d = res.setdefault(p, {})
            for k, f in enumerate(feats):
                drops = []
                for _ in range(3):
                    Xp = X.copy()
                    Xp[:, k] = rng.permutation(Xp[:, k])
                    v = gp.spearman(m.predict(Xp).astype(float), y)
                    drops.append(base - v if np.isfinite(v) else 0.0)
                d[f] = d.get(f, 0.0) + float(np.mean(drops))
    presence = {f: 0 for f in feats}
    for p, d in res.items():
        for f in [f for f, _ in sorted(d.items(), key=lambda kv: -kv[1])[:top]]:
            presence[f] += 1
    return {"pairs": len(res), "presence_top5": dict(sorted(presence.items(), key=lambda kv: -kv[1]))}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--car", required=True)
    ap.add_argument("--heads", nargs="+", required=True)
    ap.add_argument("--threads", type=int, default=int(os.environ.get("FL_N_JOBS", "1")))
    ap.add_argument("--pairs", nargs="*", default=None)
    ap.add_argument("--pool2", action="store_true", help="цикл 2: пул без общерыночных ix_* / xr_* (наборы Q<N>, файлы *_q)")
    ap.add_argument("--any-id", default="", help="цикл 2, п. 5б: отбор на всех барах пула по меткам out/e_lab/<any-id> (наборы A<N>)")
    ap.add_argument("--every", type=int, default=12, help="выборка отбора на всех барах — каждый N-й час")
    ap.add_argument("--pool3", action="store_true", help="цикл 3: pool2 без общерыночных mk__* (наборы R<N>, файлы *_r; с --any-id — пул без MK_MARKET)")
    a = ap.parse_args()
    if a.any_id:
        return main_any(a)
    if a.pool3:
        return main_pool3(a)
    if a.pool2:
        return main_pool2(a)
    t_all = time.time()
    pool = [f for f in gp.pool_features() if f not in CHAIN_DEP]
    pairs = a.pairs or [x[:-8] for x in sorted(os.listdir(os.path.join(BASE, "out", "e_lab", a.car))) if x.endswith(".feather")]
    D = gp.load(a.car, pool, a.heads, pairs, [])
    od = os.path.join(BASE, "out", "e_2")
    os.makedirs(os.path.join(od, f"sel_{a.car}"), exist_ok=True)
    spath = os.path.join(od, f"sets_{a.car}.json")
    sets = json.load(open(spath)) if os.path.exists(spath) else {}
    md = [f"# Блок F — отбор признаков под голову ({a.car}; сетапы обеих сторон, отбор 2022–2024, hold-out 2025; модель ботов XGBoost)", "",
          "| голова | набор | признаков | IC 2025 обе / лонг / шорт | пол обе / лонг / шорт | новых групп в наборе (ix / ga / xr / gk8) |", "|---|---|---:|---|---|---|"]
    abl_rows = []
    for h in a.heads:
        t0 = time.time()
        df = frame(D["blocks"], pool, h)
        res = {"head": h, "car": a.car}
        variants = {"vif": select(df, pool, True), "novif": select(df, pool, False)}
        for nm, excl in (("noix", ("ix_",)), ("noga", ("ga_",)), ("nonew", NEW)):
            variants[nm] = select(df, [f for f in pool if not f.startswith(excl)], True)
        res["variants"] = variants
        res["sets"] = {}
        for n in (10, 15, 25):
            res["sets"][f"P{n}"] = variants["vif"]["final"][:n] + ["side"]
            res["sets"][f"P{n}nv"] = variants["novif"]["final"][:n] + ["side"]
        for nm in ("noix", "noga", "nonew"):
            res["sets"][f"P15_{nm}"] = variants[nm]["final"][:15] + ["side"]
        res["holdout"] = {k: holdout(df, v, a.threads) for k, v in res["sets"].items()}
        res["fi_pairs"] = fi_pairs(df, res["sets"]["P15"], a.threads)
        res["secs"] = round(time.time() - t0, 1)
        json.dump(res, open(os.path.join(od, f"sel_{a.car}", f"{h}.json"), "w"), ensure_ascii=False, indent=1)
        for k, v in res["sets"].items():
            sets.setdefault(k, {})[h] = v
        for k, v in res["sets"].items():
            ho = res["holdout"][k]
            nn = [sum(f.startswith(p) for f in v) for p in ("ix_", "ga_", "xr_", "gk_8")]
            md.append(f"| {h} | {k} | {len(v) - 1} | {ho.get('ic_B', float('nan')):.3f} / {ho.get('ic_L', float('nan')):.3f} / {ho.get('ic_S', float('nan')):.3f} | "
                      f"{ho.get('floor_B', float('nan')):.3f} / {ho.get('floor_L', float('nan')):.3f} / {ho.get('floor_S', float('nan')):.3f} | "
                      f"{' / '.join(map(str, nn))} |")
        abl_rows.append((h, {k: res["holdout"][k].get("ic_B", float("nan")) for k in ("P15", "P15_noix", "P15_noga", "P15_nonew")},
                         sum(f.startswith(NEW) for f in res["sets"]["P15"])))
        md.append(f"|  | топ-15 (VIF): {' '.join(res['sets']['P15'][:-1])} | | | | |")
        top_fi = list(res["fi_pairs"]["presence_top5"].items())[:6]
        md.append(f"|  | FI по парам ({res['fi_pairs']['pairs']} пар, «в топ-5 у N пар»): {', '.join(f'{f} {n}' for f, n in top_fi)} | | | | |")
        print(f"{h}: {res['secs']} с; P15 IC 2025 {res['holdout']['P15'].get('ic_B', float('nan')):.3f}", flush=True)
    md += ["", "## Абляция новых групп (набор 15 с VIF-отсевом; IC hold-out 2025, обе стороны)", "",
           "| голова | полный пул | без ix_* | без ga_* | без обеих | новых в топ-15 |", "|---|---:|---:|---:|---:|---:|"]
    for h, d, nn in abl_rows:
        md.append(f"| {h} | {d['P15']:.3f} | {d['P15_noix']:.3f} | {d['P15_noga']:.3f} | {d['P15_nonew']:.3f} | {nn} / 15 |")
    json.dump(sets, open(spath, "w"), ensure_ascii=False, indent=1)
    open(os.path.join(od, f"select_{a.car}.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"SELECT_OK {time.time() - t_all:.0f} с")


def main_any(a: argparse.Namespace) -> None:
    """Цикл 2, п. 5б (в): отбор под голову стороны на ВСЕХ барах пула (метки out/e_lab/<any-id>, `ge_labels_any.py`: y_<голова>_l / _s) — популяция как у bot51; строки отбора —
    каждый --every-й час (выборка по времени, все пары), окно 2022–2024; пул — признаки кэша части 1 (новые группы на всех барах не строились; без CHAIN_DEP); вариант «с VIF»
    (A10 / A15). Hold-out — модель на выборке 2022-01 … 2025-01 (минус purge головы), IC на СЕТАПАХ F1а-фин 2025 этой стороны против пола (3 перемешивания).
    Выход: out/e_2/sel_<car>/<голова>_<сторона>_a.json, наборы A10 / A15 (ключ — голова стороны) в sets_<car>.json, сводка select_<car>_a.md."""
    t_all = time.time()
    pool = [f for f in gp.pool_features() if f not in CHAIN_DEP and not f.startswith(NEW) and f != "side"]
    if getattr(a, "pool3", False):                                         # цикл 3: без общерыночных mk__* и mk__corr72 (решение 28.10 14:15; наборы A<N> — только головы запуска)
        pool = [f for f in pool if f not in gp.MK_MARKET and f != "mk__corr72"]
    lmeta = json.load(open(os.path.join(BASE, "out", "e_lab", a.any_id, "_meta.json")))
    pairs = a.pairs or [x[:-8] for x in sorted(os.listdir(os.path.join(BASE, "out", "e_lab", a.car))) if x.endswith(".feather")]
    hs_all = [f"{h}_{sx}" for h in a.heads for sx in ("l", "s")]
    sel_parts, ho_parts = [], []
    for p in mr_pool.pair_order(pairs):
        c = pd.read_feather(os.path.join(gp.CACHE, f"{p}.feather"), columns=["date"] + pool)
        c["date"] = pd.to_datetime(c["date"], utc=True)
        y = pd.read_feather(os.path.join(BASE, "out", "e_lab", a.any_id, f"{p}.feather"), columns=["date"] + [f"y_{h}" for h in hs_all])
        y["date"] = pd.to_datetime(y["date"], utc=True)
        su = pd.read_feather(os.path.join(BASE, "out", "e_lab", a.car, f"{p}.feather"), columns=["date", "setup"])
        su["date"] = pd.to_datetime(su["date"], utc=True)
        d = c.merge(y, on="date", how="left").merge(su, on="date", how="left")
        d["setup"] = d["setup"].fillna(0).astype(np.int8)
        d["_T"] = d["date"].values.astype("datetime64[ns]").astype(np.int64)
        d["_pair"] = p
        sel_parts.append(d[(d["date"].dt.hour % a.every == 0)])
        ho_parts.append(d[d["setup"] != 0])
    S = pd.concat(sel_parts, ignore_index=True)
    H = pd.concat(ho_parts, ignore_index=True)
    od = os.path.join(BASE, "out", "e_2")
    os.makedirs(os.path.join(od, f"sel_{a.car}"), exist_ok=True)
    spath = os.path.join(od, f"sets_{a.car}.json")
    sets = json.load(open(spath)) if os.path.exists(spath) else {}
    md = [f"# Блок F цикла 2 — отбор под голову стороны на ВСЕХ барах пула (п. 5б (в); метки {a.any_id}, выборка — каждый {a.every}-й час; пул кэша части 1 {len(pool)}; "
          f"hold-out — сетапы {a.car} 2025 этой стороны)", "",
          "| голова | набор | признаков | строк отбора | IC 2025 на сетапах стороны | пол | топ-15 |", "|---|---|---:|---:|---|---|---|"]
    t1 = pd.Timestamp(SEL1, tz="UTC").value
    for hs in hs_all:
        t0 = time.time()
        sv = 1 if hs.endswith("_l") else -1
        purge = int(lmeta["purge_bars"][hs]) * 3600 * 10 ** 9
        df = S.rename(columns={f"y_{hs}": "_y"})
        sel = df[(df["_T"] >= pd.Timestamp(SEL0, tz="UTC").value) & (df["_T"] < t1 - purge) & df["_y"].notna()]
        from feature_lab.core.pipeline import run_selection
        st = run_selection(sel[pool].reset_index(drop=True), sel["_y"].reset_index(drop=True), dict(SEL_CFG, vif_filter=True))
        final = list(st.get("final_features", []))
        perm = st.get("perm_scores", {})
        order = [f for f, _ in sorted(((f, perm.get(f, 0.0)) for f in final), key=lambda kv: -kv[1])]
        res = {"head": hs, "car": a.car, "any_id": a.any_id, "every": a.every, "rows": int(len(sel)), "final": order, "sets": {}}
        tr = sel[np.isfinite(sel[order[:15]].to_numpy(dtype=float)).all(axis=1)] if order else sel.iloc[:0]
        te = H[(H["_T"] >= t1) & (H["_T"] < pd.Timestamp(HOLD1, tz="UTC").value) & (H["setup"] == sv) & H[f"y_{hs}"].notna()]
        for n in (10, 15):
            fs = order[:n]
            res["sets"][f"A{n}"] = fs
            sets.setdefault(f"A{n}", {})[hs] = fs
        fs = order[:15]
        ic, fl = float("nan"), float("nan")
        if fs and len(tr) >= mr_pool.MIN_TRAIN_ROWS:
            te2 = te[np.isfinite(te[fs].to_numpy(dtype=float)).all(axis=1)]
            yte = te2[f"y_{hs}"].to_numpy(dtype=float)
            p_ = fit_pred(tr, te2, fs, tr["_y"].to_numpy(dtype=np.float32), 42, a.threads)
            ic = gp.spearman(p_, yte)
            flv = []
            for s in (1, 2, 3):
                ysh = tr["_y"].to_numpy(dtype=np.float32).copy()
                np.random.default_rng(100 + s).shuffle(ysh)
                flv.append(gp.spearman(fit_pred(tr, te2, fs, ysh, 42, a.threads), yte))
            flv = [v for v in flv if np.isfinite(v)]
            fl = float(np.percentile(flv, 95)) if flv else float("nan")
        res["holdout"] = {"ic": ic, "floor": fl, "n_tr": int(len(tr)), "n_te": int(len(te))}
        res["secs"] = round(time.time() - t0, 1)
        json.dump(res, open(os.path.join(od, f"sel_{a.car}", f"{hs}_a.json"), "w"), ensure_ascii=False, indent=1)
        md.append(f"| {hs} | A15 | {len(fs)} | {len(sel)} | {ic:.3f} | {fl:.3f} | {' '.join(fs)} |")
        print(f"{hs}: {res['secs']} с; IC 2025 {ic:.3f} (пол {fl:.3f})", flush=True)
    json.dump(sets, open(spath, "w"), ensure_ascii=False, indent=1)
    open(os.path.join(od, f"select_{a.car}_a.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"SELECT_OK {time.time() - t_all:.0f} с")


def main_pool2(a: argparse.Namespace) -> None:
    """Цикл 2 (§2.6 п. 2): отбор под голову на пуле pool2 — варианты «с VIF» (Q10 / Q15 / Q25), «без VIF» (Q15nv), без ga_* (Q15_noga); hold-out 2025 и FI по парам — как цикл 1.
    Выход: out/e_2/sel_<car>/<голова>_q.json, наборы Q* в out/e_2/sets_<car>.json (наборы цикла 1 не меняются), сводка out/e_2/select_<car>_q.md."""
    t_all = time.time()
    pool = pool2([f for f in gp.pool_features() if f not in CHAIN_DEP])
    pairs = a.pairs or [x[:-8] for x in sorted(os.listdir(os.path.join(BASE, "out", "e_lab", a.car))) if x.endswith(".feather")]
    D = gp.load(a.car, pool, a.heads, pairs, [])
    od = os.path.join(BASE, "out", "e_2")
    os.makedirs(os.path.join(od, f"sel_{a.car}"), exist_ok=True)
    spath = os.path.join(od, f"sets_{a.car}.json")
    sets = json.load(open(spath)) if os.path.exists(spath) else {}
    md = [f"# Блок F цикла 2 — отбор под голову на пуле п. 2 ({a.car}; ix_* — только «пара против рынка» {len(IX_PAIR)}, без общерыночных ix_* и xr_*; "
          f"пул {len(pool)} признаков; отбор 2022–2024, hold-out 2025; модель ботов XGBoost)", "",
          "| голова | набор | признаков | IC 2025 обе / лонг / шорт | пол обе / лонг / шорт | новых в наборе (ix пары / ga / gk8) |", "|---|---|---:|---|---|---|"]
    for h in a.heads:
        t0 = time.time()
        df = frame(D["blocks"], pool, h)
        res = {"head": h, "car": a.car, "pool": "pool2", "pool_n": len(pool), "ix_pair": list(IX_PAIR)}
        variants = {"vif": select(df, pool, True), "novif": select(df, pool, False),
                    "noga": select(df, [f for f in pool if not f.startswith("ga_")], True)}
        res["variants"] = variants
        res["sets"] = {f"Q{n}": variants["vif"]["final"][:n] + ["side"] for n in (10, 15, 25)}
        res["sets"]["Q15nv"] = variants["novif"]["final"][:15] + ["side"]
        res["sets"]["Q15_noga"] = variants["noga"]["final"][:15] + ["side"]
        res["holdout"] = {k: holdout(df, v, a.threads) for k, v in res["sets"].items()}
        res["fi_pairs"] = fi_pairs(df, res["sets"]["Q15"], a.threads)
        res["secs"] = round(time.time() - t0, 1)
        json.dump(res, open(os.path.join(od, f"sel_{a.car}", f"{h}_q.json"), "w"), ensure_ascii=False, indent=1)
        for k, v in res["sets"].items():
            sets.setdefault(k, {})[h] = v
            ho = res["holdout"][k]
            nn = [sum(f in IX_PAIR for f in v), sum(f.startswith("ga_") for f in v), sum(f == "gk_8" for f in v)]
            md.append(f"| {h} | {k} | {len(v) - 1} | {ho.get('ic_B', float('nan')):.3f} / {ho.get('ic_L', float('nan')):.3f} / {ho.get('ic_S', float('nan')):.3f} | "
                      f"{ho.get('floor_B', float('nan')):.3f} / {ho.get('floor_L', float('nan')):.3f} / {ho.get('floor_S', float('nan')):.3f} | {' / '.join(map(str, nn))} |")
        md.append(f"|  | топ-15 (VIF): {' '.join(res['sets']['Q15'][:-1])} | | | | |")
        top_fi = list(res["fi_pairs"]["presence_top5"].items())[:6]
        md.append(f"|  | FI по парам ({res['fi_pairs']['pairs']} пар, «в топ-5 у N пар»): {', '.join(f'{f} {n}' for f, n in top_fi)} | | | | |")
        print(f"{h}: {res['secs']} с; Q15 IC 2025 {res['holdout']['Q15'].get('ic_B', float('nan')):.3f}", flush=True)
    json.dump(sets, open(spath, "w"), ensure_ascii=False, indent=1)
    open(os.path.join(od, f"select_{a.car}_q.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"SELECT_OK {time.time() - t_all:.0f} с")


def main_pool3(a: argparse.Namespace) -> None:
    """Цикл 3 (§2.7 п. 3): отбор под голову на пуле pool3 (pool2 без общерыночных mk__*, mk__corr72 оставлен) — варианты «с VIF» (R10 / R15 / R25), «без VIF» (R15nv),
    без ga_* (R15_noga), без mk__corr72 (R15x — пул без всех рыночных mk__*); абляция «с / без mk__*» на голову: Q15 цикла 2 (pool2, out/e_2/sel_<car>/<голова>_q.json) —
    R15 — R15x. Hold-out 2025 и FI по парам — как цикл 1. Выход: out/e_2/sel_<car>/<голова>_r.json, наборы R* в sets_<car>.json, сводка out/e_2/select_<car>_r.md."""
    t_all = time.time()
    base = [f for f in gp.pool_features() if f not in CHAIN_DEP]
    pool = gp.pool3(base)
    pool_x = gp.pool3(base, corr72=False)
    pairs = a.pairs or [x[:-8] for x in sorted(os.listdir(os.path.join(BASE, "out", "e_lab", a.car))) if x.endswith(".feather")]
    D = gp.load(a.car, pool, a.heads, pairs, [])
    od = os.path.join(BASE, "out", "e_2")
    os.makedirs(os.path.join(od, f"sel_{a.car}"), exist_ok=True)
    spath = os.path.join(od, f"sets_{a.car}.json")
    sets = json.load(open(spath)) if os.path.exists(spath) else {}
    md = [f"# Блок F цикла 3 — отбор под голову на пуле п. 3 ({a.car}; pool2 без общерыночных mk__* {len(gp.MK_MARKET)}: {', '.join(gp.MK_MARKET)}; mk__corr72 оставлен; "
          f"пул {len(pool)} признаков; отбор 2022–2024, hold-out 2025; модель ботов XGBoost)", "",
          "| голова | набор | признаков | IC 2025 обе / лонг / шорт | пол обе / лонг / шорт | в наборе: ix пары / ga / g_pos / mk__corr72 |", "|---|---|---:|---|---|---|"]
    abl = []
    for h in a.heads:
        t0 = time.time()
        df = frame(D["blocks"], pool, h)
        res = {"head": h, "car": a.car, "pool": "pool3", "pool_n": len(pool), "mk_market": list(gp.MK_MARKET)}
        variants = {"vif": select(df, pool, True), "novif": select(df, pool, False),
                    "noga": select(df, [f for f in pool if not f.startswith("ga_")], True), "nocorr": select(df, pool_x, True)}
        res["variants"] = variants
        res["sets"] = {f"R{n}": variants["vif"]["final"][:n] + ["side"] for n in (10, 15, 25)}
        res["sets"]["R15nv"] = variants["novif"]["final"][:15] + ["side"]
        res["sets"]["R15_noga"] = variants["noga"]["final"][:15] + ["side"]
        res["sets"]["R15x"] = variants["nocorr"]["final"][:15] + ["side"]
        res["holdout"] = {k: holdout(df, v, a.threads) for k, v in res["sets"].items()}
        res["fi_pairs"] = fi_pairs(df, res["sets"]["R15"], a.threads)
        res["secs"] = round(time.time() - t0, 1)
        json.dump(res, open(os.path.join(od, f"sel_{a.car}", f"{h}_r.json"), "w"), ensure_ascii=False, indent=1)
        for k, v in res["sets"].items():
            sets.setdefault(k, {})[h] = v
            ho = res["holdout"][k]
            nn = [sum(f in IX_PAIR for f in v), sum(f.startswith("ga_") for f in v), sum(f == "grid_geometry__g_pos" for f in v), sum(f == "mk__corr72" for f in v)]
            md.append(f"| {h} | {k} | {len(v) - 1} | {ho.get('ic_B', float('nan')):.3f} / {ho.get('ic_L', float('nan')):.3f} / {ho.get('ic_S', float('nan')):.3f} | "
                      f"{ho.get('floor_B', float('nan')):.3f} / {ho.get('floor_L', float('nan')):.3f} / {ho.get('floor_S', float('nan')):.3f} | {' / '.join(map(str, nn))} |")
        md.append(f"|  | топ-15 (VIF): {' '.join(res['sets']['R15'][:-1])} | | | | |")
        top_fi = list(res["fi_pairs"]["presence_top5"].items())[:6]
        md.append(f"|  | FI по парам ({res['fi_pairs']['pairs']} пар, «в топ-5 у N пар»): {', '.join(f'{f} {n}' for f, n in top_fi)} | | | | |")
        qp = os.path.join(od, f"sel_{a.car}", f"{h}_q.json")
        q = json.load(open(qp))["holdout"].get("Q15", {}) if os.path.exists(qp) else {}
        qs = sets.get("Q15", {}).get(h, [])
        abl.append((h, q, res["holdout"]["R15"], res["holdout"]["R15x"], sum(f.startswith("mk__") and f not in ("mk__hour_sin", "mk__hour_cos", "mk__dow_sin", "mk__dow_cos") for f in qs)))
        print(f"{h}: {res['secs']} с; R15 IC 2025 {res['holdout']['R15'].get('ic_B', float('nan')):.3f}", flush=True)
    md += ["", "## Абляция «с / без mk__*» (набор 15 с VIF-отсевом; IC hold-out 2025 обе / лонг / шорт)", "",
           "| голова | Q15 цикла 2 (все mk__*) | рыночных mk__* в Q15 | R15 (без общерыночных, mk__corr72 есть) | R15x (без mk__corr72) |", "|---|---|---:|---|---|"]
    f3 = lambda d: f"{d.get('ic_B', float('nan')):.3f} / {d.get('ic_L', float('nan')):.3f} / {d.get('ic_S', float('nan')):.3f}"  # noqa: E731
    for h, q, r, x, nmk in abl:
        md.append(f"| {h} | {f3(q)} | {nmk} | {f3(r)} | {f3(x)} |")
    json.dump(sets, open(spath, "w"), ensure_ascii=False, indent=1)
    open(os.path.join(od, f"select_{a.car}_r.md"), "w").write("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"SELECT_OK {time.time() - t_all:.0f} с")


if __name__ == "__main__":
    main()
