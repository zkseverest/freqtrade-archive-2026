"""Аудит П7: якорь с ФИКСИРОВАННЫМ знаком по паре × году; распределение dist_abs на кресте и вне."""
from __future__ import annotations
import sys, warnings
from pathlib import Path
warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
from sklearn.metrics import roc_auc_score

ROOT = Path("/home/dev/trade")
for p in (str(ROOT), str(ROOT / "analytics")):
    sys.path.insert(0, p)
from feature_lab.core.pipeline import build_all_groups
from analytics.signals._ma_cross_core import atr as ma_atr, cross_dir, primary_params
from analytics.signals.ma_cross_any import compute as cross_mask

DATA = ROOT / "user-data-ai/data/binance/futures"
OUT = Path(sys.argv[1])
PAIRS = ["XLM", "XRP", "ATOM", "AVAX", "DOGE", "BAND", "FIL", "SOL", "LINK"]
SL, TP, H = 1.5, 3.0, 24
C, G = "ma_cross_context__", "ma_geometry__"
ANCH = [C + "vol_rank_200", C + "natr_14", C + "atr_ratio_7_28", C + "rvol_20", C + "parkinson_20", C + "bb_width_20"]


def heads(df: pd.DataFrame) -> np.ndarray:
    """Порт build_heads стенда: sl = 1 если стоп раньше тейка; NaN вне креста и в хвосте."""
    sp, lp, k = primary_params()
    n = len(df)
    op, hi, lo = df["open"].to_numpy(float), df["high"].to_numpy(float), df["low"].to_numpy(float)
    a = ma_atr(df).to_numpy(float)
    cd = cross_dir(df, sp, lp, k).to_numpy(float)
    sl = np.full(n, np.nan)
    for t in range(n - H - 1):
        d = cd[t]
        if d == 0.0:
            continue
        atr_t, entry = a[t], op[t + 1]
        if not np.isfinite(atr_t) or atr_t <= 0 or not np.isfinite(entry):
            continue
        hh, ll = hi[t + 1:t + 1 + H], lo[t + 1:t + 1 + H]
        if d > 0:
            tph, slh = hh >= entry + TP * atr_t, ll <= entry - SL * atr_t
        else:
            tph, slh = ll <= entry - TP * atr_t, hh >= entry + SL * atr_t
        ti = int(np.argmax(tph)) if tph.any() else H + 1
        si = int(np.argmax(slh)) if slh.any() else H + 1
        sl[t] = 0.0 if ti < si else (1.0 if si <= H else 0.0)
    return sl


def auc(y: np.ndarray, x: np.ndarray) -> float:
    ok = np.isfinite(y) & np.isfinite(x)
    if ok.sum() < 10 or len(set(y[ok].tolist())) < 2:
        return float("nan")
    return float(roc_auc_score(y[ok], x[ok]))


rows, dist_rows, ev_frames = [], [], []
for pair in PAIRS:
    df = pd.read_feather(DATA / f"{pair}_USDT_USDT-4h-futures.feather").set_index("date")
    df = df[~df.index.duplicated(keep="first")].sort_index()
    X, _ = build_all_groups(df, ["ma_geometry", "ma_geometry_ext", "ma_cross_context"])
    mask = cross_mask(df).fillna(False).to_numpy(bool)
    y = heads(df)
    year = df.index.year
    ev = mask & np.isfinite(y) & (year >= 2023) & (year <= 2025)
    for yr in (2023, 2024, 2025, "pooled"):
        sel = ev if yr == "pooled" else (ev & (year == yr))
        r = {"pair": pair, "year": yr, "n": int(sel.sum()), "sl_rate": float(np.nanmean(y[sel]))}
        for c in ANCH:
            r[c.split("__")[-1]] = round(auc(y[sel], X[c].to_numpy(float)[sel]), 4)
        rows.append(r)
    # dist_abs: на баре креста и вне (2022–2025, где признак определён)
    da = X[G + "dist_abs"].to_numpy(float)
    okd = np.isfinite(da) & (year >= 2022) & (year <= 2025)
    dist_rows.append({"pair": pair,
                      "dist_abs_cross_med": float(np.nanmedian(da[okd & mask])),
                      "dist_abs_cross_p90": float(np.nanpercentile(da[okd & mask], 90)),
                      "dist_abs_noncross_med": float(np.nanmedian(da[okd & ~mask])),
                      "dist_abs_noncross_p10": float(np.nanpercentile(da[okd & ~mask], 10)),
                      "share_event_rows": float(mask[okd].mean())})
    e = X.loc[ev, ANCH + [G + "dist_abs"]].copy()
    e["pair"], e["y_sl"] = pair, y[ev]
    ev_frames.append(e)
    print(pair, "готово", flush=True)

pd.DataFrame(rows).to_csv(OUT / "audit_anchor_fixed_sign.csv", index=False)
pd.DataFrame(dist_rows).to_csv(OUT / "audit_dist_abs.csv", index=False)
pd.concat(ev_frames).reset_index().to_parquet(OUT / "audit_events_anchors.parquet")
print("OK")
