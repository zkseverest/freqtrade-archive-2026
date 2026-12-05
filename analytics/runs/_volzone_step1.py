#!/usr/bin/env python3
"""
VolZone, шаг 1 (журнал `MACross_VolZone_Research.md` §1): карты «PF по зонам vol_rank» по 10 парам,
устойчивость формы по годам, учёт слота и walk-forward v0 сделочной карты.

Вход: сделки голых баз (`base_trades.jsonl`) + feather 4h (vol_rank на последнем закрытом баре перед входом).
Выход: печать таблиц + CSV в analytics/runs/emv_pool/volzone1/.
"""
from __future__ import annotations

import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).parent))
import importlib

m = importlib.import_module("_emv_prescreen")

OUT = Path("/home/dev/trade/analytics/runs/emv_pool/volzone1")
PAIR_ORDER = ["XLM", "OP", "ATOM", "XRP", "XRP520", "AVAX", "DOGE", "BAND", "FIL", "1INCH"]
BINS, LABELS = m.BINS, m.LABELS
MIN_N_BAD, CI_N = 15, 1000
WF_MIN_TRADES, WF_ZONE_MIN_N, WF_ZONE_PF = 40, 20, 1.0
RNG = np.random.default_rng(11)


def load_all() -> dict[str, pd.DataFrame]:
    """Сделки всех пар с vol_rank и p на входе; ВСЕ годы, отсортированы по времени закрытия."""
    t = m.load_trades(m.Path("/home/dev/trade/analytics/runs/emv_pool/prescreen/base_trades.jsonl"))
    t["close"] = pd.to_datetime(t["close"], utc=True)
    t["hours"] = (t["close"] - t["open"]).dt.total_seconds() / 3600
    out = {}
    for key in PAIR_ORDER:
        d = m.attach_state(t[t["key"] == key], key)
        d["bin"] = pd.cut(d["vr"], BINS, labels=LABELS, right=False)
        out[key] = d.sort_values("close").reset_index(drop=True)
    return out


def ci_mean(x: np.ndarray) -> tuple[float, float]:
    """Bootstrap CI95 среднего PnL."""
    if len(x) < 5:
        return float("nan"), float("nan")
    bs = RNG.choice(x, size=(CI_N, len(x)), replace=True).mean(axis=1)
    return float(np.quantile(bs, 0.025)), float(np.quantile(bs, 0.975))


def maps_and_slot(d: pd.DataFrame, key: str) -> tuple[pd.DataFrame, list[str]]:
    """Карта пары по всей истории + плохие зоны по критерию §1.1."""
    total_h = d["hours"].sum()
    rows, bad = [], []
    for b in LABELS:
        g = d[d["bin"] == b]
        lo, hi = ci_mean(g["profit_abs"].to_numpy())
        is_bad = len(g) >= MIN_N_BAD and g["profit_abs"].mean() < 0 and hi < 1.0
        if is_bad:
            bad.append(b)
        rows.append({"pair": key, "bin": b, "N": len(g), "pnl": round(g["profit_abs"].sum(), 1),
                     "pf": round(m.pf(g["profit_abs"]), 2), "mean": round(g["profit_abs"].mean(), 2),
                     "ci_lo": round(lo, 2), "ci_hi": round(hi, 2),
                     "time_share": round(g["hours"].sum() / total_h, 2),
                     "entry_share": round(len(g) / len(d), 2), "bad": is_bad})
    return pd.DataFrame(rows), bad


def shape_stability(d: pd.DataFrame) -> tuple[float, str, pd.DataFrame]:
    """Спирмен формы (PF по бинам) между годами + держится ли худший бин."""
    yrs = sorted(d["year"].unique())
    mat = {}
    for y in yrs:
        g = d[d["year"] == y]
        if len(g) < 25:
            continue
        mat[y] = pd.Series({b: m.pf(g.loc[g["bin"] == b, "profit_abs"]) for b in LABELS})
    tbl = pd.DataFrame(mat).replace(np.inf, 9.99)
    rhos = []
    ys = list(tbl.columns)
    for i in range(len(ys)):
        for j in range(i + 1, len(ys)):
            v = tbl[[ys[i], ys[j]]].dropna()
            if len(v) >= 4:
                rhos.append(v.corr(method="spearman").iloc[0, 1])
    worst_all = pd.Series({b: d.loc[d["bin"] == b, "profit_abs"].sum() for b in LABELS}).idxmin()
    hold = [1 if tbl[y].get(worst_all, np.nan) <= tbl[y].median() else 0 for y in ys if not np.isnan(tbl[y].get(worst_all, np.nan))]
    hold_s = f"{sum(hold)}/{len(hold)}" if hold else "—"
    return (float(np.mean(rhos)) if rhos else float("nan")), f"{worst_all} ({hold_s})", tbl.round(2)


def walk_forward(d: pd.DataFrame) -> dict:
    """v0: expanding сделочная карта → гейт входов следующего месяца в зонах PF<1 (N≥20)."""
    d = d.copy()
    d["month"] = d["open"].dt.tz_convert(None).dt.to_period("M")
    months = sorted(d["month"].unique())
    gated_idx = []
    for mo in months:
        cur = d[d["month"] == mo]
        hist = d[d["close"] < mo.to_timestamp().tz_localize("UTC")]
        if len(hist) < WF_MIN_TRADES:
            continue
        bad_zones = [b for b in LABELS
                     if (hist["bin"] == b).sum() >= WF_ZONE_MIN_N
                     and m.pf(hist.loc[hist["bin"] == b, "profit_abs"]) < WF_ZONE_PF]
        gated_idx += list(cur[cur["bin"].isin(bad_zones)].index)
    g = d.loc[gated_idx, "profit_abs"]
    rest_mask = ~d.index.isin(gated_idx)
    first = next((mo for mo in months if len(d[d["close"] < mo.to_timestamp().tz_localize("UTC")]) >= WF_MIN_TRADES), None)
    scored = d[d["month"] >= first] if first is not None else d.iloc[0:0]
    r = d.loc[rest_mask, "profit_abs"]
    return {"N_gated": len(g), "pnl_gated": round(g.sum(), 1), "pf_gated": round(m.pf(g), 2),
            "N_rest": int(rest_mask.sum()), "pnl_rest": round(r.sum(), 1), "pf_rest": round(m.pf(r), 2),
            "gated_share": round(len(g) / max(len(scored), 1), 2)}


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    data = load_all()
    all_maps, shape_rows, wf_rows, year_tabs = [], [], [], {}
    for key, d in data.items():
        mp, bad = maps_and_slot(d, key)
        all_maps.append(mp)
        rho, worst, tbl = shape_stability(d)
        year_tabs[key] = tbl
        shape = ("оба хвоста" if ("0-.2" in bad and ".8-1" in bad) else
                 "штиль" if "0-.2" in bad else "ураган" if ".8-1" in bad else
                 "середина" if bad else "плоско")
        shape_rows.append({"pair": key, "N": len(d), "years": f"{d['year'].min()}–{d['year'].max()}",
                           "bad_zones": ",".join(bad) if bad else "—", "shape": shape,
                           "rho_years": round(rho, 2), "worst_bin_hold": worst})
        wf_rows.append({"pair": key, **walk_forward(d)})

    maps = pd.concat(all_maps)
    maps.to_csv(OUT / "maps.csv", index=False)
    shapes = pd.DataFrame(shape_rows)
    shapes.to_csv(OUT / "shapes.csv", index=False)
    wf = pd.DataFrame(wf_rows)
    wf.to_csv(OUT / "walkforward_v0.csv", index=False)
    with open(OUT / "yearly_pf.txt", "w") as f:
        for k, tbl in year_tabs.items():
            f.write(f"== {k} ==\n{tbl.to_string()}\n\n")

    pd.set_option("display.width", 220)
    print("=== КАРТЫ (вся история; bad = средний PnL<0 и CI95⁺<1 при N≥15) ===")
    print(maps.to_string(index=False))
    print("\n=== ФОРМА И УСТОЙЧИВОСТЬ ===")
    print(shapes.to_string(index=False))
    print("\n=== WALK-FORWARD v0 (снятые против оставшихся, вне обучения) ===")
    print(wf.to_string(index=False))
    ok = (wf["pf_gated"] < wf["pf_rest"]).sum()
    print(f"\nПар с PF снятых < PF оставшихся: {ok}/10 · Σ PnL снятых: {wf['pnl_gated'].sum():+.1f} "
          f"· Σ PnL оставшихся: {wf['pnl_rest'].sum():+.1f}")


if __name__ == "__main__":
    main()
