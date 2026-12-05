"""
Grid 1h / 4h, часть 2, блок M2.0 (бриф `agent/factory/briefs/Grid_1h4h_P2_2026-10.md` §2.3, `feedback_label_horizon_from_trade_stats`): горизонты меток от фактических стопов.
Таблица «носитель × ТФ × сторона: сделок, стопов N / %, p25 / p50 / p80 / p90 времени до стопа (часы и бары ТФ), доля у барьера, время до выхода p50 / p80» и распределение MAE
(в ATR ТФ сигнального бара, от цены первого входа до худшей цены 1h за сделку) у сделок со стопом и без — пороги «ниже стопа» (p80 / p90 MAE незастопившихся). IS 2022–2025.
    python analytics/runs/grid_range/gp_stopstats.py --runs "1h:F1а=h_6m1:0" "4h:F4в=h_6m4:1" ... --out out/p_6/stopstats
  run = ТФ:метка=тег:узел.
"""
from __future__ import annotations

import argparse
import math
import os
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
DATA = "/home/dev/trade/user-data-ai/data/binance/futures"
TFH = {"1h": 1, "2h": 2, "4h": 4}
YEARS = [2022, 2023, 2024, 2025]
_H1: Dict[str, pd.DataFrame] = {}


def h1(pair: str) -> pd.DataFrame:
    if pair not in _H1:
        d = pd.read_feather(os.path.join(DATA, f"{pair}_USDT_USDT-1h-futures.feather"), columns=["date", "high", "low"])
        d["date"] = pd.to_datetime(d["date"], utc=True)
        _H1[pair] = d.set_index("date").sort_index()
    return _H1[pair]


def mae_atr(t: pd.DataFrame) -> np.ndarray:
    """MAE сделки в ATR ТФ сигнального бара: (p0 − мин. low 1h) / ATR для лонга, (макс. high − p0) / ATR для шорта; окно — час входа … час выхода."""
    out = np.full(len(t), np.nan)
    for k, r in enumerate(t.itertuples()):
        d = h1(r.pair)
        a0 = d.index.searchsorted(r.open)
        a1 = d.index.searchsorted(r.open + pd.Timedelta(hours=float(r.dur_h)), side="right")
        seg = d.iloc[a0:max(a1, a0 + 1)]
        atr = float(r.atr_pct) * float(r.p0) / 100.0
        if atr <= 0 or seg.empty:
            continue
        out[k] = (float(r.p0) - float(seg["low"].min())) / atr if int(r.side) == 1 else (float(seg["high"].max()) - float(r.p0)) / atr
    return out


def q(x: np.ndarray, p: float) -> float:
    x = x[np.isfinite(x)]
    return float(np.quantile(x, p)) if len(x) else float("nan")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--runs", nargs="+", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    L: List[str] = ["# M2.0 — горизонты от фактических стопов и MAE (36 пар, IS 2022–2025; Grid 1h / 4h, часть 2)", "",
                    "Бары — вверх до целого бара ТФ; барьер — выход по времени (`time`); MAE — в ATR ТФ сигнального бара от цены первого входа (худшая цена 1h за сделку).", "",
                    "| ТФ | носитель | сторона | сделок | стопов N / % | до стопа p25 / p50 / p80 / p90, ч | то же, баров | у барьера % | до выхода p50 / p80, ч (баров) | "
                    "MAE без стопа p50 / p80 / p90 / p95 | MAE со стопом p50 / p80 | стоп, ATR (медиана) | H-сетка (p50, p80, барьер), баров |",
                    "|---|---|---|---:|---|---|---|---:|---|---|---|---:|---|"]
    rows = []
    for spec in a.runs:
        tf, rest = spec.split(":", 1)
        label, src = rest.split("=", 1)
        tag, node = src.split(":")
        t = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        t = t[(t["node"] == int(node)) & t["year"].isin(YEARS)].copy()
        t["open"] = pd.to_datetime(t["open"], utc=True)
        t["mae"] = mae_atr(t)
        bh = TFH[tf]
        for sd, nm in ((1, "лонг"), (-1, "шорт")):
            x = t[t["side"] == sd]
            if len(x) < 30:
                continue
            st = x[x["reason"] == "stop"]
            ns = x[x["reason"] != "stop"]
            dh = st["dur_h"].astype(float).values
            qs = [q(dh, p) for p in (0.25, 0.5, 0.8, 0.9)]
            qb = [math.ceil(v / bh) if np.isfinite(v) else float("nan") for v in qs]
            ex = x["dur_h"].astype(float).values
            e50, e80 = q(ex, 0.5), q(ex, 0.8)
            stop_atr = (np.abs(st["p0"] - st["stop"]) / (st["atr_pct"] * st["p0"] / 100.0)).median() if len(st) else float("nan")
            hb = 96 // bh
            r = {"tf": tf, "label": label, "side": nm, "N": len(x), "N_stop": len(st), "stop_pct": 100 * len(st) / len(x),
                 "q25": qs[0], "q50": qs[1], "q80": qs[2], "q90": qs[3], "b50": qb[1], "b80": qb[2], "b90": qb[3],
                 "barrier_pct": 100 * float((x["reason"] == "time").mean()), "e50": e50, "e80": e80,
                 "mae_ns50": q(ns["mae"].values, 0.5), "mae_ns80": q(ns["mae"].values, 0.8), "mae_ns90": q(ns["mae"].values, 0.9), "mae_ns95": q(ns["mae"].values, 0.95),
                 "mae_s50": q(st["mae"].values, 0.5), "mae_s80": q(st["mae"].values, 0.8), "stop_atr": float(stop_atr)}
            rows.append(r)
            f = lambda v, nd=0: "—" if not np.isfinite(v) else f"{v:.{nd}f}"  # noqa: E731
            L.append(f"| {tf} | {label} | {nm} | {len(x)} | {len(st)} / {r['stop_pct']:.1f} % | {f(qs[0])} / {f(qs[1])} / {f(qs[2])} / {f(qs[3])} | "
                     f"{qb[0] if len(st) else '—'} / {qb[1] if len(st) else '—'} / {qb[2] if len(st) else '—'} / {qb[3] if len(st) else '—'} | {r['barrier_pct']:.1f} | "
                     f"{f(e50)} / {f(e80)} ({math.ceil(e50 / bh)} / {math.ceil(e80 / bh)}) | {f(r['mae_ns50'], 2)} / {f(r['mae_ns80'], 2)} / {f(r['mae_ns90'], 2)} / {f(r['mae_ns95'], 2)} | "
                     f"{f(r['mae_s50'], 2)} / {f(r['mae_s80'], 2)} | {f(r['stop_atr'], 2)} | {qb[1] if len(st) else '—'}, {qb[2] if len(st) else '—'}, {hb} |")
    os.makedirs(os.path.dirname(os.path.join(BASE, a.out)), exist_ok=True)
    pd.DataFrame(rows).to_csv(os.path.join(BASE, a.out + ".csv"), index=False)
    with open(os.path.join(BASE, a.out + ".md"), "w") as fo:
        fo.write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
