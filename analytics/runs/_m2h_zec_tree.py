#!/usr/bin/env python3
"""MACross-2H, блок ZEC (§26.3.1, группа D): дерево по крестам — какие условия на входе отличают
убыточные кресты 2023 и держатся ли найденные правила в другие годы (антифит: правило принимается
к прогону только если держит ≥ 3 других года).

События = ВСЕ кресты заданной пары скользящих (режим all), исход = барьеры SL/TP/hb как в one-карте
(вход open[t+1], ATR14 бара t, first-hit, издержки 0.12 %); флаг `taken_one` — сделка взята в режиме
одной позиции (то, что торгует стенд). Признаки — только закрытые бары ≤ t.

Выход: <out>/zec_events.csv (события с признаками и исходом), <out>/zec_tree.txt (скрин по терцилям,
деревья 2023 / все IS-годы с разбором листьев по годам, кандидаты правил «избегать»).

Запуск на VPS-2 (docker, sklearn в образе):
  python3 analytics/runs/_m2h_zec_tree.py --pair ZEC --kind wma --cross 10/50 --sl 2 --tp 6 --hb 72
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd
from sklearn.tree import DecisionTreeClassifier, DecisionTreeRegressor, export_text

_ROOT = Path(__file__).resolve().parents[2]
for _p in (str(_ROOT), str(_ROOT / "analytics")):
    if _p not in sys.path:
        sys.path.insert(0, _p)
from signals._ma_cross_core import atr as ma_atr, cross_dir, moving_average, spread  # noqa: E402

STAKE_X_LEV = 300.0
COST_FRAC = 0.0012
YEARS = [2021, 2022, 2023, 2024, 2025, 2026]
IS_YEARS = [2022, 2023, 2024, 2025]


def pf(x: np.ndarray) -> float:
    pos, neg = float(np.sum(x[x > 0])), float(-np.sum(x[x < 0]))
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def htf_sign(df: pd.DataFrame, rule: str) -> pd.Series:
    """Знак EMA5−EMA20 по закрытиям старшего периода (W/D), предыдущий закрытый период."""
    per = df.index.to_period(rule)
    pc = df["close"].groupby(per).last()
    s = np.sign(pc.ewm(span=5, adjust=False).mean() - pc.ewm(span=20, adjust=False).mean()).shift(1)
    return pd.Series(s.reindex(per).to_numpy(), index=df.index)


def events(df: pd.DataFrame, kind: str, sp: int, lp: int, sl_m: float, tp_m: float, hb: int) -> pd.DataFrame:
    """Все кресты с исходом барьеров (режим all) и флагом взятия в режиме one; признаки на баре сигнала."""
    op, cl = df["open"].to_numpy(float), df["close"].to_numpy(float)
    hi_all, lo_all = df["high"].to_numpy(float), df["low"].to_numpy(float)
    a = ma_atr(df).to_numpy(float)
    cdir = cross_dir(df, sp, lp, kind).to_numpy(float)
    ev = np.flatnonzero(cdir != 0)
    n = len(op)
    rr = tp_m / sl_m
    rows = []
    last_exit = -1
    for t in ev:
        if t >= n - hb - 1:
            continue
        risk = sl_m * a[t]
        if not np.isfinite(risk) or risk <= 0:
            continue
        d, entry = cdir[t], op[t + 1]
        cost_r = COST_FRAC * entry / risk
        hi, lo = hi_all[t + 1: t + 1 + hb], lo_all[t + 1: t + 1 + hb]
        if d > 0:
            tp_hits, sl_hits = hi >= entry + tp_m * a[t], lo <= entry - risk
            end_r = (cl[t + hb] - entry) / risk
        else:
            tp_hits, sl_hits = lo <= entry - tp_m * a[t], hi >= entry + risk
            end_r = (entry - cl[t + hb]) / risk
        tp_i = int(np.argmax(tp_hits)) if tp_hits.any() else hb + 1
        sl_i = int(np.argmax(sl_hits)) if sl_hits.any() else hb + 1
        if tp_i < sl_i:
            r, exit_i, why = rr - cost_r, t + 1 + tp_i, "tp"
        elif sl_i <= hb:
            r, exit_i, why = -1.0 - cost_r, t + 1 + sl_i, "sl"
        else:
            r, exit_i, why = float(np.clip(end_r, -1.0, rr)) - cost_r, t + hb, "time"
        taken = t + 1 > last_exit
        if taken:
            last_exit = exit_i
        rows.append({"t": t, "date": df.index[t], "year": int(df.index[t].year), "side": int(d), "R": r,
                     "usdt": r * STAKE_X_LEV * sl_m * a[t] / cl[t], "exit": why, "bars_held": exit_i - t, "taken_one": taken})
    e = pd.DataFrame(rows).set_index("t")

    # ── признаки на баре сигнала (закрытые бары ≤ t)
    c, h, l, v = df["close"], df["high"], df["low"], df["volume"]
    atr_s = ma_atr(df)
    f = pd.DataFrame(index=df.index)
    f["atr_pct"] = atr_s / c * 100
    f["vol_pct200"] = (atr_s / c).rolling(200, min_periods=100).rank(pct=True)
    f["vol_pct1000"] = (atr_s / c).rolling(1000, min_periods=300).rank(pct=True)
    f["atr_slope12"] = atr_s / atr_s.shift(12) - 1
    sp_ma = spread(df, sp, lp, kind)
    f["cross_speed"] = (sp_ma.diff() / atr_s).abs()
    f["speed_rel"] = f["cross_speed"] / f["cross_speed"].rolling(200, min_periods=100).median()
    is_cross = (cross_dir(df, sp, lp, kind) != 0).astype(float)
    f["ncross50"] = is_cross.rolling(50).sum()
    idx = np.arange(len(df))
    last_cross_idx = pd.Series(np.where(is_cross.to_numpy() > 0, idx, np.nan), index=df.index).ffill().shift(1)
    f["bars_since_cross"] = idx - last_cross_idx.to_numpy()
    net = (c - c.shift(20)).abs()
    path = c.diff().abs().rolling(20).sum().replace(0, np.nan)
    f["eff20"] = (net / path).clip(0, 1)
    for w in (6, 12, 24):
        f[f"range{w}_atr"] = (h.rolling(w).max() - l.rolling(w).min()) / atr_s
    rng24 = (h.rolling(24).max() - l.rolling(24).min()).replace(0, np.nan)
    f["pos24"] = (c - l.rolling(24).min()) / rng24
    f["ret24_atr"] = (c - c.shift(24)) / atr_s
    f["ret72_atr"] = (c - c.shift(72)) / atr_s
    ema200 = c.ewm(span=200, adjust=False).mean()
    f["slope200_atr"] = (ema200 - ema200.shift(20)) / atr_s
    f["vol_rel200"] = v / v.rolling(200, min_periods=100).mean()
    f["htf_w"] = htf_sign(df, "W")
    f["htf_d"] = htf_sign(df, "D")
    f["weekday"] = df.index.weekday
    f["hour"] = df.index.hour
    e = e.join(f.iloc[e.index.to_numpy()].set_index(e.index))
    e["along_w"] = e["side"] * e["htf_w"]
    e["along_d"] = e["side"] * e["htf_d"]
    e["along200"] = np.sign(e["slope200_atr"]) * e["side"]
    e["prev_R"] = e["R"].shift(1)
    e["prev3_R"] = e["R"].shift(1).rolling(3).mean()
    return e


def by_year(e: pd.DataFrame, mask: pd.Series, col: str = "usdt") -> str:
    """Строка N/Σ/PF по годам для подмножества событий."""
    parts = []
    for y in YEARS:
        g = e[mask & (e.year == y)]
        parts.append(f"{y % 100}:{len(g)}/{g[col].sum():+.0f}/{pf(g[col].to_numpy()):.2f}" if len(g) else f"{y % 100}:—")
    return " ".join(parts)


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: дерево по крестам ZEC")
    ap.add_argument("--pair", default="ZEC")
    ap.add_argument("--kind", default="wma")
    ap.add_argument("--cross", default="10/50")
    ap.add_argument("--sl", type=float, default=2.0)
    ap.add_argument("--tp", type=float, default=6.0)
    ap.add_argument("--hb", type=int, default=72)
    ap.add_argument("--data-dir", dest="data_dir", default="/freqtrade/data/binance/futures")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/v2_lines_zec")
    ap.add_argument("--focus-year", dest="focus_year", type=int, default=2023)
    ap.add_argument("--only-rules", dest="only_rules", action="store_true", help="печатать только шапку и раздел 4")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    sp, lp = (int(x) for x in args.cross.split("/"))
    df = pd.read_feather(Path(args.data_dir) / f"{args.pair}_USDT_USDT-2h-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.set_index("date")
    df = df[~df.index.duplicated(keep="first")].sort_index()
    e = events(df, args.kind, sp, lp, args.sl, args.tp, args.hb)
    e = e[e.year.isin(YEARS)]
    e.to_csv(out / "zec_events.csv")

    feats = ["atr_pct", "vol_pct200", "vol_pct1000", "atr_slope12", "cross_speed", "speed_rel", "ncross50", "bars_since_cross",
             "eff20", "range6_atr", "range12_atr", "range24_atr", "pos24", "ret24_atr", "ret72_atr", "slope200_atr",
             "vol_rel200", "along_w", "along_d", "along200", "weekday", "hour", "side", "prev_R", "prev3_R"]
    L = [f"=== {args.pair} {args.kind}{sp}/{lp} SL {args.sl} TP {args.tp} hb {args.hb}: событий {len(e)} (взято в one: {int(e.taken_one.sum())}) ===",
         "по годам (all / one): " + " ".join(f"{y % 100}:{(e.year == y).sum()}/{((e.year == y) & e.taken_one).sum()}" for y in YEARS),
         "Σ USDT all по годам: " + by_year(e, pd.Series(True, index=e.index)),
         "Σ USDT one по годам: " + by_year(e, e.taken_one), ""]

    # ── 1. скрин по терцилям каждого признака: фокусный год против остальных IS
    L.append(f"--- 1. Терцили признаков (границы по всем событиям): PF в {args.focus_year} и в остальных IS-годах, N ---")
    fy = e.year == args.focus_year
    rest = e.year.isin([y for y in IS_YEARS if y != args.focus_year])
    rows = []
    masks: dict[tuple[str, str], pd.Series] = {}
    for fcol in feats:
        s = e[fcol]
        if s.nunique() <= 3:
            bins = {str(v): s == v for v in sorted(s.dropna().unique())}
        else:
            q = s.quantile([1 / 3, 2 / 3]).to_numpy()
            bins = {f"≤{q[0]:.2f}": s <= q[0], f"≤{q[1]:.2f}": (s > q[0]) & (s <= q[1]), f">{q[1]:.2f}": s > q[1]}
        for name, m in bins.items():
            m = m.fillna(False)
            masks[(fcol, name)] = m
            rows.append({"признак": fcol, "ячейка": name, f"N{args.focus_year % 100}": int((m & fy).sum()),
                         f"PF{args.focus_year % 100}": round(pf(e.loc[m & fy, "usdt"].to_numpy()), 2),
                         f"Σ{args.focus_year % 100}": round(e.loc[m & fy, "usdt"].sum()),
                         "N_ост": int((m & rest).sum()), "PF_ост": round(pf(e.loc[m & rest, "usdt"].to_numpy()), 2),
                         "Σ_ост": round(e.loc[m & rest, "usdt"].sum())})
    pd.set_option("display.width", 250)
    L.append(pd.DataFrame(rows).to_string(index=False))
    L.append("")

    # ── 2. деревья
    X = e[feats].fillna(e[feats].median())
    for title, mask in ((f"обучение на {args.focus_year}", fy), ("обучение на всех IS-годах", e.year.isin(IS_YEARS))):
        for kind_t, model in (("классификатор win=R>0", DecisionTreeClassifier(max_depth=3, min_samples_leaf=30, random_state=42)),
                              ("регрессия R", DecisionTreeRegressor(max_depth=3, min_samples_leaf=30, random_state=42))):
            y = (e.R > 0).astype(int) if kind_t.startswith("класс") else e.R
            model.fit(X[mask], y[mask])
            L.append(f"--- 2. Дерево ({title}; {kind_t}; глубина ≤ 3, лист ≥ 30) ---")
            L.append(export_text(model, feature_names=feats, max_depth=3, decimals=2))
            leaf = model.apply(X)
            L.append("листья → N/Σ/PF по годам (правило листа применено ко ВСЕМ событиям):")
            for lf in np.unique(leaf):
                m = pd.Series(leaf == lf, index=e.index)
                L.append(f"  лист {lf}: {by_year(e, m)}")
            L.append("")

    # ── 3. кандидаты «избегать»: терцильные ячейки с PF < 0.8 в фокусном году и N ≥ 25 — эффект исключения по годам
    L.append(f"--- 3. Кандидаты «не входить» (ячейка с PF{args.focus_year % 100} < 0.8, N ≥ 25): Σ по годам БЕЗ этих событий (all) ---")
    L.append("база all:            " + by_year(e, pd.Series(True, index=e.index)))
    cand = pd.DataFrame(rows)
    cand = cand[(cand[f"PF{args.focus_year % 100}"] < 0.8) & (cand[f"N{args.focus_year % 100}"] >= 25)]
    for _, r in cand.iterrows():
        name = r["ячейка"]
        keep = ~masks[(r["признак"], name)]
        held = sum(1 for yv in YEARS if yv != args.focus_year and e.loc[keep & (e.year == yv), "usdt"].sum() >= e.loc[e.year == yv, "usdt"].sum())
        L.append(f"без {r['признак']} {name}: {by_year(e, keep)}  | улучшает {held} других лет из 5")
    L.append("")

    # ── 4. правила по исходу ПРЕДЫДУЩЕЙ ВЗЯТОЙ сделки — честная пересимуляция режима one
    #    (то, что видит стенд: последняя закрытая сделка пары). Исход креста не зависит от слота,
    #    поэтому режим one восстанавливается из таблицы событий точно (как simulate_one карты).
    L.append("--- 4. Режим one с правилом по последней закрытой сделке (пересимуляция слота) ---")
    ev_sorted = e.sort_index()
    t_arr = ev_sorted.index.to_numpy()
    held_arr = ev_sorted.bars_held.to_numpy()
    r_arr, u_arr, y_arr = ev_sorted.R.to_numpy(), ev_sorted.usdt.to_numpy(), ev_sorted.year.to_numpy()
    ex_arr = ev_sorted.exit.to_numpy()

    def resim(rule: str, k: int = 0) -> pd.Series:
        last_exit, last_r, last_ex = -1, np.nan, ""
        take = np.zeros(len(t_arr), bool)
        for i, t in enumerate(t_arr):
            if t + 1 <= last_exit:
                continue
            recent = (t - last_exit) <= k if k else True
            skip = False
            if rule == "skip_prev_win":
                skip = np.isfinite(last_r) and last_r > 0 and recent
            elif rule == "skip_prev_tp":
                skip = last_ex == "tp" and recent
            elif rule == "skip_prev_loss":
                skip = np.isfinite(last_r) and last_r < 0 and recent
            elif rule == "skip_prev_sl":
                skip = last_ex == "sl" and recent
            if skip:
                continue
            take[i] = True
            last_exit, last_r, last_ex = t + held_arr[i], r_arr[i], ex_arr[i]
        return pd.Series(take, index=ev_sorted.index)

    for rule, k in (("none", 0), ("skip_prev_win", 0), ("skip_prev_tp", 0), ("skip_prev_win", 24), ("skip_prev_win", 72),
                    ("skip_prev_loss", 0), ("skip_prev_sl", 0)):
        tk = resim(rule, k)
        label = f"{rule}{'' if not k else f' (≤{k} свечей после выхода)'}"
        L.append(f"  {label:42s}: {by_year(ev_sorted, tk)}")
    (out / "zec_tree.txt").write_text("\n".join(L))
    if args.only_rules:
        print("\n".join(L[:4] + L[-9:]))
    else:
        print("\n".join(L))


if __name__ == "__main__":
    main()
