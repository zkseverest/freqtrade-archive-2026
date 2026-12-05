"""
Grid-Range M (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §5·0, блок А): ОДНА модель на все пары — walk-forward по кэшу
признаков и меток 36 пар (`out/ml_pool/cache_2h/<пара>.feather`, `gl_fl_select.py cache`) без freqtrade. Порт
`analytics/runs/mr_range/ml_pooled.py` с метками `grid_labels`:
  * переобучение каждые C дней с первой датой предсказания --start (2021-07-01) по --end;
  * окно обучения головы — [s − 365 д, s − purge), purge = горизонт метки (rg / dg — барьер носителя 96 ч, mae / hold — H баров,
    ext — 2·O баров) → метки обучающих баров не заглядывают в окно предсказания;
  * строки обучения: метка конечна и признаки головы конечны; рыночные головы — бары маски головы (вес w) + прочие бары с долей --sub
    (вес 1/sub); маска рыночной головы — база --mask-base (any | g | gw | ...) по стороне головы (mae / hold → лонг-сетапы, maes / holds →
    шорт-сетапы, ext → обе; all — все бары с весом 1); головы rg / dg — только бары сетапа своего носителя (вес 1; вне сетапа метка 0 не учится);
  * предсказание — все бары пар в [s, s + C) с конечными признаками головы;
  * do_predict = 1 на популяции m_dp (все признаки пула конечны, одна на все головы) с даты --start.
Выход — дамп формата FreqAI: `pred/<id>/<пара>.feather` (date, do_predict, &-<голова>, ref_*) → стенд (ось ml); `pred/<id>/_meta.json`.

    FL_N_JOBS=2 bash runs/run_py_ml.sh analytics/runs/grid_range/gl_pooled.py --id m1_A_s42 --heads mae_8 maes_8 hold_8 holds_8 \
        [--set P] [--set-for голова=набор] [--wmult 1] [--sub 1.0] [--mask-base any] [--seed 42] [--probe 2]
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
import gl_fl_select as fs  # noqa: E402

OUT = fs.OUT
PRED = "/home/dev/trade/analytics/runs/grid_range/pred"
TRAIN_PARAMS = {"n_estimators": 400, "learning_rate": 0.02, "max_depth": 6, "min_child_weight": 10, "subsample": 0.7,
                "colsample_bytree": 0.7, "gamma": 0, "reg_alpha": 0.5, "reg_lambda": 2.0, "tree_method": "hist", "verbosity": 0}
SEED_SUB = 7


def purge_hours(head: str) -> int:
    """Горизонт метки в часах (зазор конца окна обучения)."""
    return fs.head_horizon(head) * int(fs.TF[:-1])


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--id", required=True)
    ap.add_argument("--heads", nargs="+", required=True)
    ap.add_argument("--sets", default=os.path.join(OUT, "sets_2h.json"))
    ap.add_argument("--set", default="P")
    ap.add_argument("--set-for", nargs="*", default=[], help="набор отдельной головы: голова=имя набора")
    ap.add_argument("--cadence", type=int, default=30, help="каденция переобучения, дней")
    ap.add_argument("--train-days", type=int, default=365)
    ap.add_argument("--wmult", type=float, default=1.0, help="вес баров маски своей головы")
    ap.add_argument("--sub", type=float, default=1.0, help="доля прочих баров в обучении рыночных голов (вес × 1/sub)")
    ap.add_argument("--mask-base", default="any", help="база маски веса рыночных голов: any | g | k1 | k3 | gw | gn | k6 | all")
    ap.add_argument("--min-rows", type=int, default=200, help="минимум строк обучения головы в окне (иначе окно головы пропускается)")
    ap.add_argument("--seed", type=int, default=42)
    ap.add_argument("--threads", type=int, default=int(os.environ.get("FL_N_JOBS", "1")))
    ap.add_argument("--start", default="2021-07-01")
    ap.add_argument("--end", default="2026-10-01")
    ap.add_argument("--pairs", nargs="*", default=None)
    ap.add_argument("--probe", type=int, default=0, help="только первые N окон (замер времени), без дампа")
    ap.add_argument("--cache", default="cache_2h", help="каталог кэша в out/ml_pool (блок Г: cache_2h_p1 — свечи со сдвигом 1 ч)")
    a = ap.parse_args()
    fs.CACHE = a.cache
    from xgboost import XGBRegressor

    t_all = time.time()
    sets = json.load(open(a.sets))
    per_head = dict(x.split("=", 1) for x in a.set_for)
    head_feats: Dict[str, List[str]] = {}
    for h in a.heads:
        sname = per_head.get(h, a.set)
        if sname not in sets or h not in sets[sname]:
            raise SystemExit(f"нет набора {sname} для головы {h}")
        head_feats[h] = list(sets[sname][h])
    feats = list(dict.fromkeys(f for h in head_feats for f in head_feats[h]))
    fidx = {f: i for i, f in enumerate(feats)}
    pairs = a.pairs or fs.pairs_present()
    mask_of = {h: (fs.head_mask_col(h, None) if fs.is_outcome(h) else fs.head_mask_col(h, a.mask_base)) for h in a.heads}
    mcols = sorted({c for c in mask_of.values() if c != "m_all"})

    # --- загрузка: X float32 (строки пар подряд), метки, маски, популяция, правила ref_* (для дампа) ---
    lens, ref_cols = [], None
    for p in pairs:
        d = fs.load_cache(p, ["date"])
        lens.append(len(d))
        if ref_cols is None:
            allc = pd.read_feather(os.path.join(OUT, a.cache, f"{p}.feather")).columns
            ref_cols = [c for c in allc if c.startswith("ref_")]
    n = int(np.sum(lens))
    X = np.empty((n, len(feats)), dtype=np.float32)
    T = np.empty(n, dtype=np.int64)
    Y = {h: np.empty(n, dtype=np.float32) for h in a.heads}
    M = {c: np.zeros(n, dtype=bool) for c in mcols}
    DP = np.zeros(n, dtype=bool)
    REF = {c: np.empty(n, dtype=np.float32) for c in ref_cols}
    off = np.concatenate([[0], np.cumsum(lens)]).astype(np.int64)
    for i, p in enumerate(pairs):
        cols = ["date", "m_dp"] + feats + [f"y_{h}" for h in a.heads] + mcols + ref_cols
        d = pd.read_feather(os.path.join(OUT, a.cache, f"{p}.feather"), columns=list(dict.fromkeys(cols)))
        s, e = off[i], off[i + 1]
        T[s:e] = pd.to_datetime(d["date"], utc=True).values.astype("datetime64[ns]").astype(np.int64)
        X[s:e] = d[feats].to_numpy(dtype=np.float32)
        for h in a.heads:
            Y[h][s:e] = d[f"y_{h}"].to_numpy(dtype=np.float32)
        for c in mcols:
            M[c][s:e] = d[c].to_numpy().astype(bool)
        DP[s:e] = d["m_dp"].to_numpy().astype(bool)
        for c in ref_cols:
            REF[c][s:e] = d[c].to_numpy(dtype=np.float32)
        del d
    X[~np.isfinite(X)] = np.nan
    fin = {h: np.isfinite(X[:, [fidx[f] for f in head_feats[h]]]).all(axis=1) for h in head_feats}
    u = np.random.default_rng(SEED_SUB).random(n)
    print(f"[{a.id}] пар {len(pairs)} · строк {n} · признаков {len(feats)} · голов {len(a.heads)} · C {a.cadence} д · вес {a.wmult} · "
          f"sub {a.sub} · маска {a.mask_base} · сид {a.seed} · потоков {a.threads} · загрузка {time.time() - t_all:.0f} с", flush=True)

    # --- walk-forward ---
    P = {h: np.full(n, np.nan, dtype=np.float32) for h in a.heads}
    covered = np.zeros(n, dtype=bool)
    starts = pd.date_range(pd.Timestamp(a.start, tz="UTC"), pd.Timestamp(a.end, tz="UTC"), freq=f"{a.cadence}D", inclusive="left")
    day_ns = 86400 * 10 ** 9
    t_end_all = pd.Timestamp(a.end, tz="UTC").value
    params = dict(TRAIN_PARAMS)
    params["n_jobs"] = int(a.threads)
    params["random_state"] = int(a.seed)
    win_secs, rows_log, gaps = [], [], []
    tf_h = int(fs.TF[:-1])
    for wi, s in enumerate(starts):
        if a.probe and wi >= a.probe:
            break
        tw = time.time()
        s_ns = s.value
        e_ns = min(s_ns + a.cadence * day_ns, t_end_all)
        pr = (T >= s_ns) & (T < e_ns)
        covered |= pr
        for h in a.heads:
            tr = (T >= s_ns - a.train_days * day_ns) & (T < s_ns - purge_hours(h) * 3600 * 10 ** 9) & np.isfinite(Y[h]) & fin[h]
            mc_ = M[mask_of[h]] if mask_of[h] != "m_all" else None
            if fs.is_outcome(h):
                tr &= mc_
                w = np.ones(int(tr.sum()), dtype=np.float32)
            elif mc_ is None:
                w = np.ones(int(tr.sum()), dtype=np.float32)
            else:
                tr &= mc_ | (u < a.sub)
                w = np.where(mc_[tr], np.float32(a.wmult), np.float32(1.0 / a.sub)).astype(np.float32)
            if tr.sum() < a.min_rows:
                continue
            cols = [fidx[f] for f in head_feats[h]]
            mdl = XGBRegressor(**params)
            mdl.fit(X[tr][:, cols], Y[h][tr], sample_weight=w)
            pidx = np.flatnonzero(pr & fin[h])
            if len(pidx):
                P[h][pidx] = mdl.predict(X[pidx][:, cols]).astype(np.float32)
            rows_log.append((wi, h, int(tr.sum()), int(mc_[tr].sum()) if mc_ is not None else 0))
            gaps.append((wi, h, (s_ns - int(T[tr].max())) / (tf_h * 3600 * 10 ** 9), purge_hours(h) / tf_h))
        win_secs.append(time.time() - tw)
        if wi < 3 or wi % 10 == 0:
            print(f"  окно {wi + 1}/{len(starts)} {s.date()} — {win_secs[-1]:.1f} с (строк обучения: "
                  f"{[(r[1], r[2], r[3]) for r in rows_log if r[0] == wi][:4]})", flush=True)
    meta = {"id": a.id, "tf": fs.TF, "heads": a.heads, "set": a.set, "set_for": per_head, "cadence": a.cadence, "train_days": a.train_days,
            "wmult": a.wmult, "sub": a.sub, "mask_base": a.mask_base, "masks": mask_of, "seed": a.seed, "threads": a.threads,
            "start": a.start, "end": a.end, "pairs": len(pairs), "windows": len(win_secs), "windows_total": len(starts),
            "sec_per_window": float(np.mean(win_secs)) if win_secs else None, "secs_total": time.time() - t_all, "features": len(feats),
            "head_feats": head_feats, "rows_med": {h: float(np.median([r[2] for r in rows_log if r[1] == h])) for h in a.heads
                                                   if any(r[1] == h for r in rows_log)},
            "windows_trained": {h: int(sum(1 for r in rows_log if r[1] == h)) for h in a.heads},
            "purge_gap_bars": {h: {"min": float(min(g[2] for g in gaps if g[1] == h)), "label_horizon_bars": float(next(g[3] for g in gaps if g[1] == h))}
                               for h in a.heads if any(g[1] == h for g in gaps)}}
    print(json.dumps(meta, ensure_ascii=False), flush=True)
    if a.probe:
        return
    od = os.path.join(PRED, a.id)
    os.makedirs(od, exist_ok=True)
    dp = (DP & covered).astype(np.float64)
    for i, p in enumerate(pairs):
        s, e = off[i], off[i + 1]
        out = pd.DataFrame({"date": pd.to_datetime(T[s:e], utc=True), "do_predict": dp[s:e]})
        for h in a.heads:
            out[f"&-{h}"] = P[h][s:e].astype(np.float64)
        for c in ref_cols:
            out[c] = REF[c][s:e].astype(np.float64)
        out.to_feather(os.path.join(od, f"{p}.feather"))
    json.dump(meta, open(os.path.join(od, "_meta.json"), "w"), ensure_ascii=False, indent=1)
    print(f"[{a.id}] дамп {len(pairs)} пар → {od}; всего {time.time() - t_all:.0f} с", flush=True)


if __name__ == "__main__":
    main()
