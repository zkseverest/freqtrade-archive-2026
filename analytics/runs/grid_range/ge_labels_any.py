"""
Grid 1h, часть 7, цикл 2, e·21 (бриф `agent/factory/briefs/Grid_1h4h_P7_2026-10.md` §2.6 п. 1 (в), п. 5б): метки ML на ВСЕХ барах пула — популяция «как у bot51» (маска any,
sub 1.0: все бары с весом 1; головы по сторонам, как mae_13 / maes_13 bot51) — по области / ATR / ценам узла опоры (F1а-фин), те же формулы, что у меток сетапов `ge_labels.py`:
  cont_p50_l / cont_p50_s, cont_p80_l / cont_p80_s — режим держится K баров (K — p50 / p80 времени до стопа стороны из S1): ≥ 80 % закрытий 1h t+1 … t+K внутри области VAL..VAH
      бара t и нет закрытия за областью дальше 1 ATR бара (закрытий с данными ≥ max(1, K // 2), иначе NaN; t + K ≥ конца ряда — NaN);
  extw12_l / extw12_s — дно min low[t−2..t] (вершина max high) — экстремум окна [t − 12, t + 12] (вне окна ряда — NaN);
  mae<сотые>_<H>_l / _s — MAE от входа open[t+1] за H баров t+1 … t+H (сделки нет — без выхода по цели, как bot51) < h ATR бара t (h 1.5 / 2.0 / 2.5; H — p50 / p80 стороны).
Паритет (PARITY_OK): на сетапах опоры (out/e_lab/<ref-car>) cont_p50 / cont_p80 / extw12 стороны сетапа = меткам ge_labels (MAE не сверяется — у сетапов путь до min(H, выход)).
Выход: out/e_lab/<id>/<пара>.feather (date, y_*; float32, zstd), _meta.json (горизонты, purge головы = горизонт + 1 бар, доли, паритет).
    CPUS=4 MEM=4g bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_labels_any.py --nodes analytics/runs/grid_range/nodes_e_0a.json --node 0 --id f1a_any \
        --hz-name F1а-фин --ref-car f1a
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from multiprocessing import Pool
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
from analytics.runs.grid_range import gc_stand as gs  # noqa: E402

BASE = "/home/dev/trade/analytics/runs/grid_range"
YEARS = [2021, 2022, 2023, 2024, 2025, 2026]
MAE_H = (1.5, 2.0, 2.5)
O = 12


def hz_of(stats: Dict, name: str) -> Dict[int, Dict[str, int]]:
    """Как `ge_labels.hz_of`: p50 / p80 времени до стопа стороны (ч, округление)."""
    out = {}
    for s, sn in ((1, "лонг"), (-1, "шорт")):
        st = stats[f"{name}|{sn}"]
        out[s] = {"p50": int(round(st["tts_p50"])), "p80": int(round(st["tts_p80"]))}
    return out


def fwd(x: np.ndarray, w: int, fn: str) -> np.ndarray:
    """Свёртка окна x[j .. j + w − 1] (nanmin / nanmax: NaN пропускаются, всё NaN — NaN) — значение в позиции j."""
    r = pd.Series(x[::-1]).rolling(w, min_periods=1)
    v = (r.min() if fn == "min" else r.max()).values[::-1]
    return v.copy()


def back(x: np.ndarray, w: int, fn: str) -> np.ndarray:
    """Свёртка окна x[j − w + 1 .. j] (nanmin / nanmax) — значение в позиции j."""
    r = pd.Series(x).rolling(w, min_periods=1)
    return (r.min() if fn == "min" else r.max()).values.copy()


def shift(x: np.ndarray, k: int) -> np.ndarray:
    """y[j] = x[j + k] (за краем — NaN)."""
    y = np.full(len(x), np.nan)
    if k >= 0:
        y[:len(x) - k] = x[k:]
    else:
        y[-k:] = x[:len(x) + k]
    return y


def labels_pair(args: Tuple) -> Dict:
    pair, node, hz, ref_car = args
    t0 = time.time()
    ctx = gs.build_ctx(pair, "1h", YEARS)
    nd = gs.norm_node(node)
    ind_df = gs.indicators_for(ctx, nd)
    c1 = np.asarray(ctx["c_tf"], dtype=float)
    n = len(c1)
    val, vah = ind_df["g_val"].values.astype(float), ind_df["g_vah"].values.astype(float)
    atr = ind_df["atr14"].values.astype(float)
    with np.errstate(invalid="ignore"):
        inside = (c1 >= val) & (c1 <= vah)
        far = (c1 < val - atr) | (c1 > vah + atr)
    okc = np.isfinite(c1) & np.isfinite(val) & np.isfinite(vah)
    S_ok = np.concatenate([[0], np.cumsum(okc)])
    S_in = np.concatenate([[0], np.cumsum(inside & okc)])
    S_fr = np.concatenate([[0], np.cumsum(far & okc)])
    ii = np.arange(n)
    Y: Dict[str, np.ndarray] = {}
    for k in ("p50", "p80"):
        for s, sfx in ((1, "l"), (-1, "s")):
            K = int(hz[s][k])
            y = np.full(n, np.nan)
            v = ii + K < n
            i0, i1 = ii[v] + 1, ii[v] + 1 + K
            ok = (S_ok[i1] - S_ok[i0]).astype(float)
            ins = (S_in[i1] - S_in[i0]).astype(float)
            fr = S_fr[i1] - S_fr[i0]
            with np.errstate(invalid="ignore", divide="ignore"):
                yy = np.where(ok >= max(1, K // 2), ((ins / ok) >= 0.8) & (fr == 0), np.nan)
            y[v] = yy
            Y[f"cont_{k}_{sfx}"] = y
    hi_tf, lo_tf = ctx["tfdf"]["high"].values.astype(float), ctx["tfdf"]["low"].values.astype(float)
    op = ctx["tfdf"]["open"].values.astype(float)
    vext = (ii + O < n) & (ii - O >= 0)
    pl, ph = back(lo_tf, 3, "min"), back(hi_tf, 3, "max")
    prev_lo, prev_hi = shift(back(lo_tf, O - 2, "min"), -3), shift(back(hi_tf, O - 2, "max"), -3)   # окна t−12 … t−3
    fwd_lo, fwd_hi = shift(fwd(lo_tf, O, "min"), 1), shift(fwd(hi_tf, O, "max"), 1)                 # окна t+1 … t+12
    with np.errstate(invalid="ignore"):
        el = ((pl <= prev_lo) & (pl <= fwd_lo)).astype(float)
        es = ((ph >= prev_hi) & (ph >= fwd_hi)).astype(float)
    Y["extw12_l"] = np.where(vext, el, np.nan)
    Y["extw12_s"] = np.where(vext, es, np.nan)
    p0 = shift(op, 1)                                            # вход open[t + 1]
    for k in ("p50", "p80"):
        for s, sfx in ((1, "l"), (-1, "s")):
            H = int(hz[s][k])
            ex = shift(fwd(lo_tf, H, "min"), 1) if s == 1 else shift(fwd(hi_tf, H, "max"), 1)
            with np.errstate(invalid="ignore"):
                mae = np.maximum((p0 - ex) if s == 1 else (ex - p0), 0.0) / atr
            vm = (ii + H < n) & np.isfinite(mae) & (atr > 0)
            for h in MAE_H:
                Y[f"mae{int(round(100 * h)):03d}_{k}_{sfx}"] = np.where(vm, (mae < h).astype(float), np.nan)
    out = pd.DataFrame({"date": ctx["dates"]})
    for h, v in Y.items():
        out[f"y_{h}"] = v.astype(np.float32)
    par_bad, par_n = 0, 0
    rp = os.path.join(BASE, "out", "e_lab", ref_car, f"{pair}.feather")
    if os.path.exists(rp):                                       # паритет с метками сетапов ge_labels (сторона сетапа)
        r = pd.read_feather(rp, columns=["date", "setup", "y_cont_p50", "y_cont_p80", "y_extw12"])
        r["date"] = pd.to_datetime(r["date"], utc=True)
        m = out.assign(date=pd.to_datetime(out["date"], utc=True)).merge(r[r["setup"] != 0], on="date", how="inner")
        for hn in ("cont_p50", "cont_p80", "extw12"):
            mine = np.where(m["setup"] == 1, m[f"y_{hn}_l"], m[f"y_{hn}_s"]).astype(float)
            ref = m[f"y_{hn}"].to_numpy(dtype=float)
            both_nan = np.isnan(mine) & np.isnan(ref)
            par_bad += int((~both_nan & ~(mine == ref)).sum())
            par_n += len(m)
    yrs = pd.DatetimeIndex(ctx["dates"]).year.values
    stat = {"pair": pair, "bars": int(n), "par_bad": par_bad, "par_n": par_n,
            "finite": {h: int(np.isfinite(v).sum()) for h, v in Y.items()},
            "by_year": {int(y): int((yrs == y).sum()) for y in YEARS}, "secs": round(time.time() - t0, 1)}
    return {"df": out, "stat": stat}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nodes", required=True)
    ap.add_argument("--node", type=int, required=True)
    ap.add_argument("--id", required=True)
    ap.add_argument("--ref-car", default="f1a")
    ap.add_argument("--hz-json", default=os.path.join(BASE, "out", "e_1", "stopstats.json"))
    ap.add_argument("--hz-name", required=True)
    ap.add_argument("--pairs", nargs="*", default=None)
    ap.add_argument("--workers", type=int, default=4)
    a = ap.parse_args()
    node = json.load(open(a.nodes))[a.node]
    hz = hz_of(json.load(open(a.hz_json)), a.hz_name)
    od = os.path.join(BASE, "out", "e_lab", a.id)
    os.makedirs(od, exist_ok=True)
    pairs = a.pairs or list(gs.PAIRS_ALL)
    stats: List[Dict] = []
    t0 = time.time()
    shares: Dict[str, List[float]] = {}
    with Pool(a.workers) as pool:
        for r in pool.imap_unordered(labels_pair, [(p, node, hz, a.ref_car) for p in pairs]):
            p = r["stat"]["pair"]
            r["df"].to_feather(os.path.join(od, f"{p}.feather"), compression="zstd")
            stats.append(r["stat"])
            for c in r["df"].columns[1:]:
                v = r["df"][c].to_numpy(dtype=float)
                shares.setdefault(c[2:], []).append(float(np.nanmean(v)) if np.isfinite(v).any() else float("nan"))
            print(f"{p}: баров {r['stat']['bars']}, паритет ✗ {r['stat']['par_bad']} / {r['stat']['par_n']}, {r['stat']['secs']} с", flush=True)
    stats.sort(key=lambda x: x["pair"])
    hzp = {f"cont_{k}_{sfx}": int(hz[s][k]) + 1 for k in ("p50", "p80") for s, sfx in ((1, "l"), (-1, "s"))}
    hzp.update({"extw12_l": O + 1, "extw12_s": O + 1})
    hzp.update({f"mae{int(round(100 * h)):03d}_{k}_{sfx}": int(hz[s][k]) + 1 for h in MAE_H for k in ("p50", "p80") for s, sfx in ((1, "l"), (-1, "s"))})
    bad = sum(x["par_bad"] for x in stats)
    meta = {"id": a.id, "node": node, "hz": {str(k): v for k, v in hz.items()}, "purge_bars": hzp, "ref_car": a.ref_car, "pairs": len(stats),
            "parity_bad": bad, "parity_n": sum(x["par_n"] for x in stats), "share_mean": {k: round(float(np.nanmean(v)), 4) for k, v in shares.items()},
            "by_pair": stats, "secs": round(time.time() - t0, 1)}
    json.dump(meta, open(os.path.join(od, "_meta.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps({k: v for k, v in meta.items() if k not in ("by_pair", "node")}, ensure_ascii=False))
    print("PARITY_OK" if bad == 0 else f"PARITY_DIFF {bad}")
    print("LABELS_OK")


if __name__ == "__main__":
    main()
