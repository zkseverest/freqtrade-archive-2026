"""
Grid 1h, часть 7 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §0 п. 2, §1, §2.1 S3, §2.3): ОДНА модель XGBoost на 36 пар на голову — код окна ботов
`analytics/signals/mr_pool.py` (`fit_window` + `TRAIN_PARAMS`, сид, потоки; как `GridRangePooled` bot51 / `MRRangePooled` bot43), walk-forward без freqtrade.
LightGBM частей 1–2 не используется.

Строки — сетапы опоры (обе стороны; `out/e_lab/<car>/<пара>.feather`, setup ≠ 0 — те же события, что у порога гейта стенда); признаки — пул кэша части 1
(`pool_features_1h.json` keep, 276) + новые части 7 (`out/e_feat`: ix_* без уровней ix_lvl_*, ga_*, gk_8, xr_*) + сторона сетапа `side` (+1 / −1: одна модель на обе стороны,
метки «выше = лучше» по стороне). Окно s (каждые C дней с --start): строки пар (по имени) с T ∈ [s − train_days, s − purge), метка и признаки головы конечны (как бот);
purge = барьер + 2 бара (98 ч) у всех голов (метки исхода сделки смотрят не дальше выхода ≤ барьера) — в `fit_window` передаётся псевдоним головы `mae_<purge>`
(функция использует имя головы только для purge); веса 1 (маска = все строки сетапов, sub не действует). Прогноз — сетапы окна [s, s + C) с конечными признаками.

Режимы:
  dump   — дамп формата стенда `pred_h/<id>/<пара>.feather` (date — сетка кэша, do_predict = m_dp кэша с даты --start, &-<голова> — прогноз на сетапах, NaN на прочих барах,
           ref_* кэша — правила-контроли); `_meta.json` (окна, строки, покрытие сетапов прогнозом по годам и сторонам);
  screen — IC Спирмена прогноза и метки на сетапах 2024 / 2025 по сторонам (L / S / обе) против пола — те же walk-forward с метками, перемешанными внутри года
           (--shuffles k: сиды 1..k; пол — p95 по перемешиваниям), и якорей (правила кэша / a_*: лучший |IC| по стороне со знаком).
    CPUS=4 MEM=4g FL_N_JOBS=4 bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_pool.py screen --car f1a --heads … --set pool --start 2023-01-01 --end 2026-01-01 \
        --shuffles 3 --out analytics/runs/grid_range/out/e_1/screen_f1a.csv
    … ge_pool.py dump --id e_f1a_s42 --car f1a --heads contx … --sets analytics/runs/grid_range/out/e_2/sets_f1a.json --set P
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from typing import Dict, List, Optional

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.signals import mr_pool  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
ML = "/home/dev/trade/runs/grid_1h4h/ml_ws/analytics/runs/grid_range/out/ml_h/1h"
CACHE = os.path.join(ML, "cache_1h")
FEAT = os.environ.get("GE_FEAT") or os.path.join(BASE, "out", "e_feat")   # цикл 2: GE_FEAT=…/out/e_feat_all — новые признаки на всех барах (популяция (б) п. 1)
PRED = os.path.join(BASE, "pred_h")
PURGE_BARS = 98
ANCHORS = ("a_atr_pct", "a_vol_pct_200", "a_c1_pos", "a_past_ret_24", "a_past_ret_48", "a_past_ret_96", "ref_volrank", "ref_mae", "ref_hold", "ref_rg_k6b", "ref_dg_k6b")


# цикл 2 (бриф §2.6 п. 2, 28.10): из ix_* в ML исхода сделки — только «пара против рынка» (таблица пар idx_pairs_1h: rel / beta / corr / resid_z / rs_rank и их динамика);
# общерыночные ряды (idx_1h: ix_maj_* / ix_btc_* / … / ix_breadth_* / ix_corr_50 …) и ранги σ мажоров xr_* (тоже общерыночные) — вне пула (--pool2 скрина / отбора)
IX_PAIR = ("ix_beta_100", "ix_beta_d100", "ix_corr_100", "ix_rel_100", "ix_rel_24", "ix_rel_d24", "ix_resid_z_100", "ix_rs_rank_24")


def pool2(pool: List[str]) -> List[str]:
    """Пул цикла 2: без общерыночных ix_* и xr_*; попарные ix_* (IX_PAIR) остаются."""
    return [f for f in pool if not ((f.startswith("ix_") and f not in IX_PAIR) or f.startswith("xr_"))]


# цикл 3 (бриф §2.7 п. 3, 28.10): из пула ML-голов — общерыночные ряды кэша `gh_market.py` (один ряд на все пары); mk__corr72 оставлен по решению дословно (по коду это
# средняя попарная корреляция 36 пар, тоже общерыночная — вариант без него: pool3(…, corr72=False)); календарь mk__hour / mk__dow — не ряды рынка, остаются;
# mk__open_pos / mk__stops24 / mk__br_setup — состояние цепочки (CHAIN_DEP ge_select), вне пула отбора с цикла 1
MK_MARKET = ("mk__br_dn24", "mk__br_dn24_3atr", "mk__btc_atr_pct", "mk__btc_ret24_atr", "mk__eth_ret24_atr", "mk__ret24_mean", "mk__ret24_disp", "mk__corr_spike")


def pool3(pool: List[str], corr72: bool = True) -> List[str]:
    """Пул цикла 3: pool2 без общерыночных mk__* (MK_MARKET); corr72=False — и без mk__corr72 (абляция)."""
    drop = set(MK_MARKET) | (set() if corr72 else {"mk__corr72"})
    return [f for f in pool2(pool) if f not in drop]


def pool_features() -> List[str]:
    keep = list(json.load(open(os.path.join(ML, "pool_features_1h.json")))["keep"])
    f0 = pd.read_feather(os.path.join(FEAT, "BTC.feather")).columns
    new = [c for c in f0 if c != "date" and not c.startswith("ix_lvl_")]
    return keep + new + ["side"]


def load(car: str, feats: List[str], heads: List[str], pairs: List[str], extra: List[str]) -> Dict:
    """Строки-сетапы всех пар (пары по имени, внутри — по времени): T, X (float32), Y, side, pair, год; полная сетка дат пары и m_dp — для дампа."""
    cache_feats = [f for f in feats if f != "side"]
    blocks = []
    grids = {}
    cache_car = car.split(":", 1)[1] if car.startswith("cache:") else ""   # база части 2: сетапы и метки кэша части 1–2 (маска m_<носитель>, y_<голова>)
    for p in mr_pool.pair_order(pairs):
        if cache_car:
            lab = pd.read_feather(os.path.join(CACHE, f"{p}.feather"), columns=["date", f"m_{cache_car}_l", f"m_{cache_car}_s"] + [f"y_{h}" for h in heads])
            lab["setup"] = np.where(lab[f"m_{cache_car}_l"].astype(bool), 1, np.where(lab[f"m_{cache_car}_s"].astype(bool), -1, 0)).astype(np.int8)
        else:
            lab = pd.read_feather(os.path.join(BASE, "out", "e_lab", car, f"{p}.feather"))
        lab["date"] = pd.to_datetime(lab["date"], utc=True)
        lab = lab.set_index("date")
        cols_c = ["date", "m_dp"] + [c for c in cache_feats + extra if not c.startswith(("ix_", "ga_", "gk_8", "xr_"))]
        c = pd.read_feather(os.path.join(CACHE, f"{p}.feather"), columns=list(dict.fromkeys(cols_c)))
        c["date"] = pd.to_datetime(c["date"], utc=True)
        c = c.set_index("date")
        nf = [f for f in cache_feats + extra if f.startswith(("ix_", "ga_", "gk_8", "xr_"))]
        if nf:
            fe = pd.read_feather(os.path.join(FEAT, f"{p}.feather"), columns=["date"] + list(dict.fromkeys(nf)))
            fe["date"] = pd.to_datetime(fe["date"], utc=True)
            c = c.join(fe.set_index("date"), how="left")
        grids[p] = (c.index, c["m_dp"].to_numpy().astype(bool))
        lab = lab.reindex(c.index)
        su = lab["setup"].fillna(0).to_numpy().astype(np.int8)
        rows = np.flatnonzero(su != 0)
        d = c.iloc[rows]
        X = np.empty((len(rows), len(feats)), dtype=np.float32)
        for k, f in enumerate(feats):
            X[:, k] = su[rows].astype(np.float32) if f == "side" else d[f].to_numpy(dtype=np.float32)
        X[~np.isfinite(X)] = np.nan
        blk = {"pair": p, "T": d.index.as_unit("ns").asi8.astype(np.int64), "X": X, "side": su[rows], "rows": rows,
               "Y": {h: lab[f"y_{h}"].to_numpy(dtype=np.float32)[rows] for h in heads},
               "E": {e: d[e].to_numpy(dtype=np.float64) for e in extra if e in d.columns}}
        blocks.append(blk)
    return {"blocks": blocks, "grids": grids}


def walk_forward(blocks: List[Dict], feats: List[str], head_feats: Dict[str, List[str]], heads: List[str], start: str, end: str, cadence: int,
                 train_days: int, seed: int, threads: int, shuffle: int = 0) -> Dict:
    """Прогнозы P[pair][head] на строках-сетапах; shuffle k > 0 — метки обучения перемешаны внутри года (сид k) — пол скрина."""
    fidx = {f: i for i, f in enumerate(feats)}
    P = {b["pair"]: {h: np.full(len(b["T"]), np.nan) for h in heads} for b in blocks}
    Ytr = {}
    for b in blocks:
        Ytr[b["pair"]] = {}
        for h in heads:
            y = b["Y"][h].copy()
            if shuffle > 0:
                yrs = pd.DatetimeIndex(b["T"], tz="UTC").year.values
                rng = np.random.default_rng(1000 * shuffle + sum(map(ord, b["pair"])))
                for yy in np.unique(yrs):
                    ix = np.flatnonzero((yrs == yy) & np.isfinite(y))
                    y[ix] = y[rng.permutation(ix)]
            Ytr[b["pair"]][h] = y
    starts = mr_pool.window_starts(start, pd.Timestamp(end, tz="UTC"), cadence)
    log = []
    alias = f"mae_{PURGE_BARS}"
    t_wf = time.time()
    for wi, s in enumerate(starts):
        if wi % 5 == 0:
            print(f"    окно {wi + 1}/{len(starts)} {s.date()} · {time.time() - t_wf:.0f} с{' · перемешивание ' + str(shuffle) if shuffle else ''}", flush=True)
        s_ns = s.value
        e_ns = s_ns + cadence * mr_pool.DAY_NS
        for h in heads:
            cols = [fidx[f] for f in head_feats[h]]
            bl = []
            for b in blocks:
                Xh = b["X"][:, cols]
                fin = np.isfinite(Xh).all(axis=1)
                bl.append({"T": b["T"], "X": Xh, "Y": Ytr[b["pair"]][h], "fin": fin, "M": np.ones(len(b["T"]), dtype=bool),
                           "U": np.ones(len(b["T"]))})
            mdl, n = mr_pool.fit_window(bl, s_ns, alias, train_days, 1, 1.0, 0.5, seed, threads)
            log.append((str(s.date()), h, n, mdl is not None))
            if mdl is None:
                continue
            for b, bb in zip(blocks, bl):
                rows = np.flatnonzero((b["T"] >= s_ns) & (b["T"] < e_ns) & bb["fin"])
                if len(rows):
                    P[b["pair"]][h][rows] = mr_pool.predict_rows(mdl, bb["X"], rows)
    return {"P": P, "log": log, "windows": len(starts)}


def spearman(x: np.ndarray, y: np.ndarray) -> float:
    ok = np.isfinite(x) & np.isfinite(y)
    if ok.sum() < 30 or np.nanstd(y[ok]) == 0 or np.nanstd(x[ok]) == 0:
        return float("nan")
    return float(pd.Series(x[ok]).rank().corr(pd.Series(y[ok]).rank()))


def head_sets(a: argparse.Namespace, feats_pool: List[str]) -> Dict[str, List[str]]:
    if a.set == "pool":
        return {h: feats_pool for h in a.heads}
    sets = json.load(open(a.sets))
    per = dict(x.split("=", 1) for x in a.set_for)
    out = {}
    for h in a.heads:
        nm = per.get(h, a.set)
        fs = list(sets[nm][h])
        if "side" not in fs and not a.car.startswith("cache:"):          # база части 2 (одна сторона) — набор как в части 2, без признака стороны
            fs = fs + ["side"]
        out[h] = fs
    return out


def cmd_screen(a: argparse.Namespace) -> None:
    t0 = time.time()
    if a.min_rows > 0:                                                     # цикл 2: минимум строк окна 200 (решение пользователя 28.10)
        mr_pool.MIN_TRAIN_ROWS = int(a.min_rows)
    pool = pool3(pool_features()) if a.pool3 else pool2(pool_features()) if a.pool2 else pool_features()
    hf = head_sets(a, pool)
    feats = list(dict.fromkeys(f for h in a.heads for f in hf[h]))
    pairs = a.pairs or [os.path.basename(x)[:-8] for x in sorted(os.listdir(os.path.join(BASE, "out", "e_lab", a.car))) if x.endswith(".feather")]
    D = load(a.car, feats, a.heads, pairs, [x for x in ANCHORS])
    blocks = D["blocks"]
    print(f"[screen {a.car}] пар {len(blocks)} · сетапов {sum(len(b['T']) for b in blocks)} · признаков {len(feats)} · голов {len(a.heads)} · загрузка {time.time() - t0:.0f} с", flush=True)
    runs = {0: walk_forward(blocks, feats, hf, a.heads, a.start, a.end, a.cadence, a.train_days, a.seed, a.threads)}
    print(f"  факт: {time.time() - t0:.0f} с", flush=True)
    for k in range(1, a.shuffles + 1):                                     # пол: каденция --shuffle-cadence (по умолчанию = --cadence) — экономия времени ВПС2
        runs[k] = walk_forward(blocks, feats, hf, a.heads, a.start, a.end, a.shuffle_cadence or a.cadence, a.train_days, a.seed, a.threads, shuffle=k)
        print(f"  перемешивание {k}: {time.time() - t0:.0f} с", flush=True)
    T = np.concatenate([b["T"] for b in blocks])
    yrs = pd.DatetimeIndex(T, tz="UTC").year.values
    side = np.concatenate([b["side"] for b in blocks])
    rows = []
    for h in a.heads:
        y = np.concatenate([b["Y"][h] for b in blocks])
        preds = {k: np.concatenate([r["P"][b["pair"]][h] for b in blocks]) for k, r in runs.items()}
        for sn, sm in (("L", side == 1), ("S", side == -1), ("B", side != 0)):
            rec = {"head": h, "side": sn}
            for yy in a.years:
                m = sm & (yrs == yy)
                rec[f"n_{yy}"] = int((m & np.isfinite(y) & np.isfinite(preds[0])).sum())
                rec[f"ic_{yy}"] = spearman(preds[0][m], y[m])
                fl = [spearman(preds[k][m], y[m]) for k in range(1, a.shuffles + 1)]
                fl = [v for v in fl if np.isfinite(v)]
                rec[f"floor_{yy}"] = float(np.percentile(fl, 95)) if fl else float("nan")
                best, bname = float("nan"), ""
                for an in ANCHORS:
                    av = np.concatenate([b["E"].get(an, np.full(len(b["T"]), np.nan)) for b in blocks])
                    v = spearman(av[m], y[m])
                    if np.isfinite(v) and (not np.isfinite(best) or abs(v) > abs(best)):
                        best, bname = v, an
                rec[f"anchor_{yy}"] = best
                rec[f"anchor_name_{yy}"] = bname
                rec[f"ymean_{yy}"] = float(np.nanmean(y[m])) if m.any() else float("nan")
            y1, y2 = a.years
            ic1, ic2 = rec[f"ic_{y1}"], rec[f"ic_{y2}"]
            fl1, fl2 = rec[f"floor_{y1}"], rec[f"floor_{y2}"]
            above = np.isfinite(ic1) and np.isfinite(ic2) and ic1 > fl1 and ic2 > fl2
            if above and ic1 >= 0.15 and ic2 >= 0.15:
                v = "CANDIDATE"
            elif above:
                v = "WEAK"                                            # выше пола в оба года, но IC < 0.15 хотя бы в одном
            elif np.isfinite(ic2) and ic2 > fl2:
                v = "UNSTABLE"
            elif np.isfinite(ic1) and ic1 > fl1:
                v = "NO-TRANSFER"
            else:
                v = "NOISE"
            rec["verdict"] = v
            rows.append(rec)
    out = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    out.to_csv(a.out, index=False)
    trained = {h: sum(1 for r in runs[0]["log"] if r[1] == h and r[3]) for h in a.heads}
    meta = {"car": a.car, "heads": a.heads, "set": a.set, "features": len(feats), "pairs": len(blocks), "windows": runs[0]["windows"],
            "windows_trained": trained, "rows_med": {h: float(np.median([r[2] for r in runs[0]["log"] if r[1] == h])) for h in a.heads},
            "shuffles": a.shuffles, "shuffle_cadence": a.shuffle_cadence or a.cadence, "cadence": a.cadence, "start": a.start, "end": a.end, "seed": a.seed,
            "train_days": a.train_days, "secs": round(time.time() - t0, 1)}
    json.dump(meta, open(a.out.replace(".csv", "_meta.json"), "w"), ensure_ascii=False, indent=1)
    with pd.option_context("display.width", 250, "display.max_rows", 200):
        print(out[["head", "side"] + [f"ic_{y}" for y in a.years] + [f"floor_{y}" for y in a.years] + [f"anchor_{y}" for y in a.years] + ["verdict"]].round(3).to_string(index=False))
    print(json.dumps(meta, ensure_ascii=False))
    print("SCREEN_OK")


def cmd_dump(a: argparse.Namespace) -> None:
    t0 = time.time()
    if a.min_rows > 0:                                                     # ось «минимум строк окна» (как --min-rows 200 частей 1–2): значение модуля ботов
        mr_pool.MIN_TRAIN_ROWS = int(a.min_rows)                           # переопределяется только в этом процессе (файл mr_pool не меняется; бот — тот же ключ)
    pool = pool_features()
    hf = head_sets(a, pool)
    feats = list(dict.fromkeys(f for h in a.heads for f in hf[h]))
    lab_dir = CACHE if a.car.startswith("cache:") else os.path.join(BASE, "out", "e_lab", a.car)
    pairs = a.pairs or [os.path.basename(x)[:-8] for x in sorted(os.listdir(lab_dir)) if x.endswith(".feather")]
    allc = pd.read_feather(os.path.join(CACHE, "BTC.feather")).columns
    refs = [c for c in allc if c.startswith("ref_")] if a.refs else []   # правила кэша части 1 — по запросу (диск ВПС2: 21 колонка × 36 пар ≈ 150 МБ на дамп)
    D = load(a.car, feats, a.heads, pairs, refs)
    blocks = D["blocks"]
    wf = walk_forward(blocks, feats, hf, a.heads, a.start, a.end, a.cadence, a.train_days, a.seed, a.threads)
    od = os.path.join(PRED, a.id)
    os.makedirs(od, exist_ok=True)
    start_ns = pd.Timestamp(a.start, tz="UTC").value
    cover = {}
    for b in blocks:
        p = b["pair"]
        idx, dp = D["grids"][p]
        n = len(idx)
        out = pd.DataFrame({"date": idx, "do_predict": (dp & (idx.as_unit("ns").asi8 >= start_ns)).astype(np.float64)})
        for h in a.heads:
            v = np.full(n, np.nan)
            v[b["rows"]] = wf["P"][p][h]
            out[f"&-{h}"] = v.astype(np.float32)                           # цикл 2: без потерь (прогноз — float32 модели), вдвое меньше диска
        if refs:
            c = pd.read_feather(os.path.join(CACHE, f"{p}.feather"), columns=["date"] + refs)
            c["date"] = pd.to_datetime(c["date"], utc=True)
            c = c.set_index("date").reindex(idx)
            for r in refs:
                out[r] = c[r].to_numpy(dtype=np.float64)
        out.to_feather(os.path.join(od, f"{p}.feather"), compression="zstd")
        yrs = pd.DatetimeIndex(b["T"], tz="UTC").year.values
        for h in a.heads[:1]:
            for yy in range(2022, 2027):
                for sv, sn in ((1, "L"), (-1, "S")):
                    m = (yrs == yy) & (b["side"] == sv)
                    k = f"{yy}{sn}"
                    tot, fin = cover.get(k, (0, 0))
                    cover[k] = (tot + int(m.sum()), fin + int(np.isfinite(wf["P"][p][h][m]).sum()))
    meta = {"id": a.id, "car": a.car, "heads": a.heads, "set": a.set, "set_for": a.set_for, "head_feats": hf, "model": "xgboost mr_pool.TRAIN_PARAMS",
            "train_params": mr_pool.TRAIN_PARAMS, "seed": a.seed, "threads": a.threads, "train_days": a.train_days, "cadence": a.cadence, "start": a.start,
            "end": a.end, "purge_bars": PURGE_BARS, "min_train_rows": mr_pool.MIN_TRAIN_ROWS, "pairs": len(blocks), "windows": wf["windows"],
            "windows_trained": {h: sum(1 for r in wf["log"] if r[1] == h and r[3]) for h in a.heads},
            "rows_med": {h: float(np.median([r[2] for r in wf["log"] if r[1] == h])) for h in a.heads},
            "rows_per_window": {h: [[r[0], int(r[2]), bool(r[3])] for r in wf["log"] if r[1] == h] for h in a.heads},   # цикл 2: таблица популяций п. 1
            "coverage_first_head": {k: f"{v[1]}/{v[0]}" for k, v in sorted(cover.items())}, "secs": round(time.time() - t0, 1)}
    json.dump(meta, open(os.path.join(od, "_meta.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in meta.items() if k not in ("head_feats", "train_params", "rows_per_window")}, ensure_ascii=False))
    print(f"[{a.id}] дамп {len(blocks)} пар → {od}; {time.time() - t0:.0f} с")
    print("DUMP_OK")


def cmd_mdump(a: argparse.Namespace) -> None:
    """Часть 7, X1: рыночные головы mae_H / maes_H (метки кэша части 1 на ВСЕХ барах) моделью ботов как bot51 (`GridRangePooled`): маска any — все бары с весом 1, sub 1.0,
    purge = H (имя головы — `mr_pool.purge_bars`); набор — `--sets` / `--set` (наборы части 1); прогноз — все бары окна с конечными признаками головы. Дамп формата стенда."""
    t0 = time.time()
    sets = json.load(open(a.sets))
    hf = {h: list(sets[a.set][h]) for h in a.heads}
    feats = list(dict.fromkeys(f for h in a.heads for f in hf[h]))
    pairs = a.pairs or [x[:-8] for x in sorted(os.listdir(CACHE)) if x.endswith(".feather")]
    blocks = []
    lab_map = dict(x.split("=", 1) for x in a.lab_map) if a.lab_id else {}
    for p in mr_pool.pair_order(pairs):
        if a.lab_id:                                                   # цикл 3: кэш урезан (без y_*) — метки из out/e_lab/<lab-id> (<голова>=<колонка>, ge_lab_mk17)
            d = pd.read_feather(os.path.join(CACHE, f"{p}.feather"), columns=list(dict.fromkeys(["date", "m_dp"] + feats)))
            lb = pd.read_feather(os.path.join(BASE, "out", "e_lab", a.lab_id, f"{p}.feather"))
            lb["date"] = pd.to_datetime(lb["date"], utc=True)
            lb = lb.set_index("date").reindex(pd.DatetimeIndex(pd.to_datetime(d["date"], utc=True)))
            for h in a.heads:
                d[f"y_{h}"] = lb[lab_map.get(h, f"y_{h}")].to_numpy(dtype=np.float32)
        else:
            d = pd.read_feather(os.path.join(CACHE, f"{p}.feather"), columns=list(dict.fromkeys(["date", "m_dp"] + feats + [f"y_{h}" for h in a.heads])))
        idx = pd.DatetimeIndex(pd.to_datetime(d["date"], utc=True))
        X = d[feats].to_numpy(dtype=np.float32, copy=True)            # pandas 3: без copy — массив только для чтения
        X[~np.isfinite(X)] = np.nan
        blocks.append({"pair": p, "idx": idx, "T": idx.as_unit("ns").asi8.astype(np.int64), "X": X, "dp": d["m_dp"].to_numpy().astype(bool),
                       "Y": {h: d[f"y_{h}"].to_numpy(dtype=np.float32) for h in a.heads}})
    fidx = {f: i for i, f in enumerate(feats)}
    P = {b["pair"]: {h: np.full(len(b["T"]), np.nan) for h in a.heads} for b in blocks}
    starts = mr_pool.window_starts(a.start, pd.Timestamp(a.end, tz="UTC"), a.cadence)
    trained = {h: 0 for h in a.heads}
    for wi, s in enumerate(starts):
        s_ns = s.value
        e_ns = s_ns + a.cadence * mr_pool.DAY_NS
        for h in a.heads:
            cols = [fidx[f] for f in hf[h]]
            bl = []
            for b in blocks:
                Xh = b["X"][:, cols]
                n = len(b["T"])
                bl.append({"T": b["T"], "X": Xh, "Y": b["Y"][h], "fin": np.isfinite(Xh).all(axis=1), "M": np.ones(n, dtype=bool), "U": np.zeros(n)})
            mdl, nrows = mr_pool.fit_window(bl, s_ns, h, a.train_days, 1, 1.0, 1.0, a.seed, a.threads)
            if mdl is None:
                continue
            trained[h] += 1
            for b, bb in zip(blocks, bl):
                rows = np.flatnonzero((b["T"] >= s_ns) & (b["T"] < e_ns) & bb["fin"])
                if len(rows):
                    P[b["pair"]][h][rows] = mr_pool.predict_rows(mdl, bb["X"], rows)
        if wi % 5 == 0:
            print(f"    окно {wi + 1}/{len(starts)} {s.date()} · {time.time() - t0:.0f} с", flush=True)
    od = os.path.join(PRED, a.id)
    os.makedirs(od, exist_ok=True)
    start_ns = pd.Timestamp(a.start, tz="UTC").value
    for b in blocks:
        out = pd.DataFrame({"date": b["idx"], "do_predict": (b["dp"] & (b["T"] >= start_ns)).astype(np.float64)})
        for h in a.heads:
            out[f"&-{h}"] = P[b["pair"]][h]
        out.to_feather(os.path.join(od, f"{b['pair']}.feather"), compression="zstd")
    meta = {"id": a.id, "heads": a.heads, "set": a.set, "head_feats": hf, "model": "xgboost mr_pool.TRAIN_PARAMS, маска any (bot51)", "seed": a.seed,
            "train_days": a.train_days, "cadence": a.cadence, "start": a.start, "end": a.end, "windows": len(starts), "windows_trained": trained,
            "secs": round(time.time() - t0, 1)}
    json.dump(meta, open(os.path.join(od, "_meta.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in meta.items() if k != "head_feats"}, ensure_ascii=False))
    print("DUMP_OK")


def any_blocks(a: argparse.Namespace, feats: List[str], ylabels: List[str]) -> List[Dict]:
    """Цикл 2: блоки пар для обучения на ВСЕХ барах пула — признаки кэша части 1 (+ новые из --feat-all), метки y_<ylabel> из out/e_lab/<any-id>, сетапы опоры --car."""
    newf = [f for f in feats if f.startswith(("ix_", "ga_", "gk_8", "xr_"))]
    pairs = a.pairs or [x[:-8] for x in sorted(os.listdir(os.path.join(BASE, "out", "e_lab", a.car))) if x.endswith(".feather")]
    blocks = []
    for p in mr_pool.pair_order(pairs):
        c = pd.read_feather(os.path.join(CACHE, f"{p}.feather"), columns=["date", "m_dp"] + [f for f in feats if f not in newf])
        c["date"] = pd.to_datetime(c["date"], utc=True)
        c = c.set_index("date")
        if newf:
            fe = pd.read_feather(os.path.join(BASE, a.feat_all, f"{p}.feather"), columns=["date"] + newf)
            fe["date"] = pd.to_datetime(fe["date"], utc=True)
            c = c.join(fe.set_index("date"), how="left")
        y = pd.read_feather(os.path.join(BASE, "out", "e_lab", a.any_id, f"{p}.feather"), columns=["date"] + [f"y_{h}" for h in ylabels])
        y["date"] = pd.to_datetime(y["date"], utc=True)
        y = y.set_index("date").reindex(c.index)
        su = pd.read_feather(os.path.join(BASE, "out", "e_lab", a.car, f"{p}.feather"), columns=["date", "setup"])
        su["date"] = pd.to_datetime(su["date"], utc=True)
        su = su.set_index("date")["setup"].reindex(c.index).fillna(0).to_numpy().astype(np.int8)
        X = c[feats].to_numpy(dtype=np.float32, copy=True)
        X[~np.isfinite(X)] = np.nan
        blocks.append({"pair": p, "idx": c.index, "T": c.index.as_unit("ns").asi8.astype(np.int64), "X": X, "dp": c["m_dp"].to_numpy().astype(bool), "setup": su,
                       "Y": {h: y[f"y_{h}"].to_numpy(dtype=np.float32) for h in ylabels}})
    return blocks


def cmd_ascreen(a: argparse.Namespace) -> None:
    """Цикл 2, п. 5б (в): скрин голов стороны на ВСЕХ барах пула (как bot51; порог строк 500 или --min-rows) — модель окна по набору --set головы стороны (ключ <голова>_<l|s>
    в --sets), прогноз на сетапах опоры этой стороны; IC Спирмена 2024 / 2025 против пола (метки обучения перемешаны внутри года, --shuffles, каденция --shuffle-cadence; p95).
    CANDIDATE — IC ≥ 0.15 в обоих годах и выше пола (как скрин S3). Выход — CSV --out (голова × сторона)."""
    t0 = time.time()
    if a.min_rows > 0:
        mr_pool.MIN_TRAIN_ROWS = int(a.min_rows)
    lmeta = json.load(open(os.path.join(BASE, "out", "e_lab", a.any_id, "_meta.json")))
    sets = json.load(open(a.sets))
    hsides = [(f"{h}_{sx}", sv) for h in a.heads for sx, sv in (("l", 1), ("s", -1))]
    hf = {hs: list(sets[a.set][hs]) for hs, _ in hsides}
    feats = list(dict.fromkeys(f for hs, _ in hsides for f in hf[hs]))
    fidx = {f: i for i, f in enumerate(feats)}
    blocks = any_blocks(a, feats, [hs for hs, _ in hsides])
    print(f"[ascreen {a.any_id}] пар {len(blocks)} · баров {sum(len(b['T']) for b in blocks)} · признаков {len(feats)} · голов сторон {len(hsides)} · {time.time() - t0:.0f} с", flush=True)
    rows = []
    for hs, sv in hsides:
        cols = [fidx[f] for f in hf[hs]]
        alias = f"mae_{int(lmeta['purge_bars'][hs])}"
        runs = {}
        for k in range(0, a.shuffles + 1):
            cad = a.cadence if k == 0 else (a.shuffle_cadence or a.cadence)
            P = {b["pair"]: np.full(len(b["T"]), np.nan) for b in blocks}
            bl = []
            for b in blocks:
                Xh = b["X"][:, cols]
                y = b["Y"][hs].copy()
                if k > 0:
                    yrs = b["idx"].year.values
                    rng = np.random.default_rng(1000 * k + sum(map(ord, b["pair"])))
                    for yy in np.unique(yrs):
                        ix = np.flatnonzero((yrs == yy) & np.isfinite(y))
                        y[ix] = y[rng.permutation(ix)]
                n = len(b["T"])
                bl.append({"T": b["T"], "X": Xh, "Y": y, "fin": np.isfinite(Xh).all(axis=1), "M": np.ones(n, dtype=bool), "U": np.zeros(n)})
            for s in mr_pool.window_starts(a.start, pd.Timestamp(a.end, tz="UTC"), cad):
                s_ns = s.value
                e_ns = s_ns + cad * mr_pool.DAY_NS
                mdl, _ = mr_pool.fit_window(bl, s_ns, alias, a.train_days, 1, 1.0, 1.0, a.seed, a.threads)
                if mdl is None:
                    continue
                for b, bb in zip(blocks, bl):
                    r = np.flatnonzero((b["T"] >= s_ns) & (b["T"] < e_ns) & bb["fin"] & (b["setup"] == sv))
                    if len(r):
                        P[b["pair"]][r] = mr_pool.predict_rows(mdl, bb["X"], r)
            runs[k] = P
            print(f"  {hs}: {'факт' if k == 0 else 'перемешивание ' + str(k)} · {time.time() - t0:.0f} с", flush=True)
        rec = {"head": hs, "side": "L" if sv == 1 else "S"}
        for yy in a.years:
            yv, pv, fl = [], {k: [] for k in runs}, []
            for b in blocks:
                m = (b["setup"] == sv) & (b["idx"].year.values == yy)
                yv.append(b["Y"][hs][m])
                for k in runs:
                    pv[k].append(runs[k][b["pair"]][m])
            y = np.concatenate(yv).astype(float)
            rec[f"n_{yy}"] = int(np.isfinite(y).sum())
            rec[f"ic_{yy}"] = spearman(np.concatenate(pv[0]), y)
            flv = [spearman(np.concatenate(pv[k]), y) for k in runs if k > 0]
            flv = [v for v in flv if np.isfinite(v)]
            rec[f"floor_{yy}"] = float(np.percentile(flv, 95)) if flv else float("nan")
        y1, y2 = a.years
        ic1, ic2, f1, f2 = rec[f"ic_{y1}"], rec[f"ic_{y2}"], rec[f"floor_{y1}"], rec[f"floor_{y2}"]
        above = np.isfinite(ic1) and np.isfinite(ic2) and ic1 > f1 and ic2 > f2
        rec["verdict"] = ("CANDIDATE" if above and ic1 >= 0.15 and ic2 >= 0.15 else "WEAK" if above else
                          "UNSTABLE" if np.isfinite(ic2) and ic2 > f2 else "NO-TRANSFER" if np.isfinite(ic1) and ic1 > f1 else "NOISE")
        rows.append(rec)
        print(f"  {hs}: IC {ic1:.3f} / {ic2:.3f}, пол {f1:.3f} / {f2:.3f} → {rec['verdict']}", flush=True)
    out = pd.DataFrame(rows)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    out.to_csv(a.out, index=False)
    print(out.round(3).to_string(index=False))
    print(f"SCREEN_OK {time.time() - t0:.0f} с")


def cmd_adump(a: argparse.Namespace) -> None:
    """Цикл 2, п. 1 (в) (бриф §2.6): голова по сторонам на ВСЕХ барах пула, как bot51 (`GridRangePooled`: маска any — все бары с весом 1, sub 1.0, порог строк модуля ботов
    500 или --min-rows) — метки out/e_lab/<any-id> (`ge_labels_any.py`: y_<голова>_l / y_<голова>_s), признаки — набор головы (--sets / --set, без признака side: у модели
    стороны он постоянен) из кэша части 1 и, для новых признаков, из --feat-all (все бары); purge = горизонт метки + 1 (meta меток). Прогноз — сетапы опоры --car (e_lab):
    лонг-сетап — моделью головы _l, шорт — _s; колонка дампа &-<голова>. В meta — строки обучения каждого окна по головам сторон (таблица популяций п. 1)."""
    t0 = time.time()
    if a.min_rows > 0:
        mr_pool.MIN_TRAIN_ROWS = int(a.min_rows)
    lmeta = json.load(open(os.path.join(BASE, "out", "e_lab", a.any_id, "_meta.json")))
    sets = json.load(open(a.sets))
    hf = {h: [f for f in sets[a.set][h] if f != "side"] for h in a.heads}
    feats = list(dict.fromkeys(f for h in a.heads for f in hf[h]))
    sides = (("l", 1), ("s", -1))
    blocks = any_blocks(a, feats, [f"{h}_{sx}" for h in a.heads for sx, _ in sides])
    fidx = {f: i for i, f in enumerate(feats)}
    P = {b["pair"]: {h: np.full(len(b["T"]), np.nan) for h in a.heads} for b in blocks}
    starts = mr_pool.window_starts(a.start, pd.Timestamp(a.end, tz="UTC"), a.cadence)
    rows_log: Dict[str, List] = {}
    for wi, s in enumerate(starts):
        s_ns = s.value
        e_ns = s_ns + a.cadence * mr_pool.DAY_NS
        for h in a.heads:
            cols = [fidx[f] for f in hf[h]]
            for sx, sv in sides:
                hs = f"{h}_{sx}"
                alias = f"mae_{int(lmeta['purge_bars'][hs])}"
                bl = []
                for b in blocks:
                    Xh = b["X"][:, cols]
                    n = len(b["T"])
                    bl.append({"T": b["T"], "X": Xh, "Y": b["Y"][hs], "fin": np.isfinite(Xh).all(axis=1), "M": np.ones(n, dtype=bool), "U": np.zeros(n)})
                mdl, nrows = mr_pool.fit_window(bl, s_ns, alias, a.train_days, 1, 1.0, 1.0, a.seed, a.threads)
                rows_log.setdefault(hs, []).append([str(s.date()), int(nrows), mdl is not None])
                if mdl is None:
                    continue
                for b, bb in zip(blocks, bl):
                    rows = np.flatnonzero((b["T"] >= s_ns) & (b["T"] < e_ns) & bb["fin"] & (b["setup"] == sv))
                    if len(rows):
                        P[b["pair"]][h][rows] = mr_pool.predict_rows(mdl, bb["X"], rows)
        if wi % 5 == 0:
            print(f"    окно {wi + 1}/{len(starts)} {s.date()} · {time.time() - t0:.0f} с", flush=True)
    od = os.path.join(PRED, a.id)
    os.makedirs(od, exist_ok=True)
    start_ns = pd.Timestamp(a.start, tz="UTC").value
    cover = {}
    for b in blocks:
        out = pd.DataFrame({"date": b["idx"], "do_predict": (b["dp"] & (b["T"] >= start_ns)).astype(np.float64)})
        for h in a.heads:
            out[f"&-{h}"] = P[b["pair"]][h].astype(np.float32)               # без потерь (прогноз — float32 модели)
        out.to_feather(os.path.join(od, f"{b['pair']}.feather"), compression="zstd")
        yrs = b["idx"].year.values
        for yy in range(2022, 2027):
            for sv, sn in ((1, "L"), (-1, "S")):
                m = (yrs == yy) & (b["setup"] == sv)
                tot, fin = cover.get(f"{yy}{sn}", (0, 0))
                cover[f"{yy}{sn}"] = (tot + int(m.sum()), fin + int(np.isfinite(P[b["pair"]][a.heads[0]][m]).sum()))
    meta = {"id": a.id, "car": a.car, "any_id": a.any_id, "heads": a.heads, "set": a.set, "head_feats": hf, "model": "xgboost mr_pool.TRAIN_PARAMS, маска any (bot51), головы по сторонам",
            "seed": a.seed, "train_days": a.train_days, "cadence": a.cadence, "start": a.start, "end": a.end, "min_train_rows": mr_pool.MIN_TRAIN_ROWS, "windows": len(starts),
            "windows_trained": {k: sum(1 for r in v if r[2]) for k, v in rows_log.items()},
            "rows_med": {k: float(np.median([r[1] for r in v])) for k, v in rows_log.items()}, "rows_per_window": rows_log,
            "coverage_first_head": {k: f"{v[1]}/{v[0]}" for k, v in sorted(cover.items())}, "secs": round(time.time() - t0, 1)}
    json.dump(meta, open(os.path.join(od, "_meta.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in meta.items() if k not in ("head_feats", "rows_per_window")}, ensure_ascii=False))
    print("DUMP_OK")


def main() -> None:
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    asc = sub.add_parser("ascreen")
    asc.add_argument("--any-id", required=True)
    asc.add_argument("--car", default="f1a")
    asc.add_argument("--heads", nargs="+", required=True)
    asc.add_argument("--sets", required=True)
    asc.add_argument("--set", default="A15")
    asc.add_argument("--feat-all", default="out/e_feat_all")
    asc.add_argument("--min-rows", type=int, default=0)
    asc.add_argument("--cadence", type=int, default=30)
    asc.add_argument("--shuffles", type=int, default=3)
    asc.add_argument("--shuffle-cadence", type=int, default=90)
    asc.add_argument("--train-days", type=int, default=365)
    asc.add_argument("--seed", type=int, default=42)
    asc.add_argument("--threads", type=int, default=int(os.environ.get("FL_N_JOBS", "1")))
    asc.add_argument("--start", default="2024-01-01")
    asc.add_argument("--end", default="2026-01-01")
    asc.add_argument("--years", type=int, nargs=2, default=[2024, 2025])
    asc.add_argument("--pairs", nargs="*", default=None)
    asc.add_argument("--out", required=True)
    ad = sub.add_parser("adump")
    ad.add_argument("--id", required=True)
    ad.add_argument("--any-id", required=True, help="метки всех баров out/e_lab/<any-id> (ge_labels_any.py)")
    ad.add_argument("--car", default="f1a", help="сетапы прогноза out/e_lab/<car>")
    ad.add_argument("--heads", nargs="+", required=True)
    ad.add_argument("--sets", required=True)
    ad.add_argument("--set", default="Q15")
    ad.add_argument("--feat-all", default="out/e_feat_all", help="новые признаки на всех барах (от BASE)")
    ad.add_argument("--min-rows", type=int, default=0)
    ad.add_argument("--cadence", type=int, default=30)
    ad.add_argument("--train-days", type=int, default=365)
    ad.add_argument("--seed", type=int, default=42)
    ad.add_argument("--threads", type=int, default=int(os.environ.get("FL_N_JOBS", "1")))
    ad.add_argument("--start", default="2021-07-01")
    ad.add_argument("--end", default="2026-10-16")
    ad.add_argument("--pairs", nargs="*", default=None)
    m = sub.add_parser("mdump")
    m.add_argument("--id", required=True)
    m.add_argument("--heads", nargs="+", required=True)
    m.add_argument("--sets", required=True)
    m.add_argument("--set", default="P")
    m.add_argument("--cadence", type=int, default=30)
    m.add_argument("--train-days", type=int, default=365)
    m.add_argument("--seed", type=int, default=42)
    m.add_argument("--threads", type=int, default=int(os.environ.get("FL_N_JOBS", "1")))
    m.add_argument("--start", default="2021-07-01")
    m.add_argument("--end", default="2026-10-16")
    m.add_argument("--pairs", nargs="*", default=None)
    m.add_argument("--lab-id", default="", help="цикл 3: метки из out/e_lab/<lab-id> вместо y_* кэша (кэш ml_ws урезан)")
    m.add_argument("--lab-map", nargs="*", default=[], help="<голова>=<колонка меток>, например mae_17=y_mae17_l")
    for nm in ("screen", "dump"):
        s = sub.add_parser(nm)
        s.add_argument("--car", required=True)
        s.add_argument("--heads", nargs="+", required=True)
        s.add_argument("--sets", default="")
        s.add_argument("--set", default="pool")
        s.add_argument("--set-for", nargs="*", default=[])
        s.add_argument("--cadence", type=int, default=30)
        s.add_argument("--train-days", type=int, default=365)
        s.add_argument("--seed", type=int, default=42)
        s.add_argument("--threads", type=int, default=int(os.environ.get("FL_N_JOBS", "1")))
        s.add_argument("--start", default="2021-07-01")
        s.add_argument("--end", default="2026-10-16")
        s.add_argument("--pairs", nargs="*", default=None)
        if nm == "screen":
            s.add_argument("--shuffles", type=int, default=3)
            s.add_argument("--shuffle-cadence", type=int, default=0, help="каденция окон перемешиваний (0 — как --cadence)")
            s.add_argument("--years", type=int, nargs=2, default=[2024, 2025])
            s.add_argument("--out", required=True)
            s.add_argument("--pool2", action="store_true", help="цикл 2: пул без общерыночных ix_* / xr_* (§2.6 п. 2)")
            s.add_argument("--pool3", action="store_true", help="цикл 3: pool2 без общерыночных mk__* (§2.7 п. 3)")
            s.add_argument("--min-rows", type=int, default=0, help="минимум строк окна (0 — mr_pool.MIN_TRAIN_ROWS)")
        else:
            s.add_argument("--id", required=True)
            s.add_argument("--min-rows", type=int, default=0, help="минимум строк обучения окна (0 — mr_pool.MIN_TRAIN_ROWS = 500, как боты)")
            s.add_argument("--refs", action="store_true", help="дописать правила кэша части 1 (ref_*) — по умолчанию нет")
    a = ap.parse_args()
    {"screen": cmd_screen, "dump": cmd_dump, "mdump": cmd_mdump, "adump": cmd_adump, "ascreen": cmd_ascreen}[a.cmd](a)


if __name__ == "__main__":
    main()
