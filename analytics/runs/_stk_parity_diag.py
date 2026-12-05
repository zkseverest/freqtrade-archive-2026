"""
Диагностика расхождения числа сделок «стенд ↔ FreqAI» в паритет-проверке F3
(журнал MACross_StackVsPair_SL_Research.md §3.6).

Стенд оценивает КАЖДОЕ событие креста, freqtrade держит `max_open_trades: 1` — событие,
пришедшее при открытой позиции, пропускается. Скрипт считает, сколько событий из вошедших
по гейту стенда было бы заблокировано занятостью слота, и сравнивает предсказанное число
сделок с фактическим у FreqAI. Модель здесь не участвует — только геометрия барьеров
(вход по `open[t+1]`, выход по первому касанию SL/TP либо по тайм-барьеру H).

Запуск:  python3 analytics/runs/_stk_parity_diag.py --pairs XLM,XRP --q 80
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

_ROOT = Path(__file__).resolve().parents[2]
for _p in (str(_ROOT), str(_ROOT / "analytics")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from analytics.signals._ma_cross_core import atr as ma_atr, cross_dir, primary_params  # noqa: E402

SL_MULT, TP_MULT, HORIZON = 1.5, 3.0, 24
DATA = _ROOT / "user-data-ai" / "data" / "binance" / "futures"
RUN = _ROOT / "analytics" / "runs" / "stk1"


def exit_bars(df: pd.DataFrame) -> pd.Series:
    """
    Через сколько баров после входа закрылась бы сделка каждого события.

    Вход `open[t+1]`, барьеры от ATR бара сигнала; первое касание SL/TP внутри окна H
    (при одновременном касании в одном баре — консервативно стоп), иначе H (тайм-барьер).
    """
    sp, lp, k = primary_params()
    n = len(df)
    op = df["open"].to_numpy(float)
    hi_a, lo_a = df["high"].to_numpy(float), df["low"].to_numpy(float)
    a = ma_atr(df).to_numpy(float)
    cd = cross_dir(df, sp, lp, k).to_numpy(float)
    out = np.full(n, np.nan)
    for t in range(n - HORIZON - 1):
        d = cd[t]
        if d == 0.0:
            continue
        atr_t, entry = a[t], op[t + 1]
        if not np.isfinite(atr_t) or atr_t <= 0 or not np.isfinite(entry):
            continue
        hh, ll = hi_a[t + 1: t + 1 + HORIZON], lo_a[t + 1: t + 1 + HORIZON]
        if d > 0:
            tp_hits, sl_hits = hh >= entry + TP_MULT * atr_t, ll <= entry - SL_MULT * atr_t
        else:
            tp_hits, sl_hits = ll <= entry - TP_MULT * atr_t, hh >= entry + SL_MULT * atr_t
        tp_i = int(np.argmax(tp_hits)) if tp_hits.any() else HORIZON + 1
        sl_i = int(np.argmax(sl_hits)) if sl_hits.any() else HORIZON + 1
        first = min(tp_i, sl_i)
        out[t] = float(first + 1) if first <= HORIZON else float(HORIZON)
    return pd.Series(out, index=df.index)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", default="XLM,XRP")
    ap.add_argument("--q", default="80")
    ap.add_argument("--arm", default="pair")
    ap.add_argument("--seed", type=int, default=42)
    args = ap.parse_args()

    preds = pd.read_parquet(RUN / f"preds_{args.arm}_s{args.seed}.parquet")
    preds = preds[preds["head"] == "sl"].sort_values(["pair", "date"])
    rows: list[dict] = []
    for pair in [p.strip() for p in args.pairs.split(",")]:
        df = pd.read_feather(DATA / f"{pair}_USDT_USDT-4h-futures.feather").set_index("date")
        df = df[~df.index.duplicated(keep="first")].sort_index()
        eb = exit_bars(df)
        g = preds[preds["pair"] == pair].copy().set_index("date")
        # порог гейта — тот же, что в стенде: скользящий квантиль прошлых 50 событий
        thr = g["pred"].rolling(50, min_periods=15).quantile(float(args.q) / 100).shift(1)
        g["enter"] = (g["pred"] < thr).fillna(False)
        g["exit_bars"] = eb.reindex(g.index)
        # последовательная занятость слота: событие пропускается, если предыдущая
        # принятая сделка ещё открыта (вход на следующем баре после сигнала)
        pos = df.index.get_indexer(g.index)
        busy_until = -1
        taken = np.zeros(len(g), dtype=bool)
        for i, (p_i, ent, eb_i) in enumerate(zip(pos, g["enter"].to_numpy(),
                                                 g["exit_bars"].to_numpy())):
            if not ent or not np.isfinite(eb_i):
                continue
            if p_i + 1 <= busy_until:
                continue
            taken[i] = True
            busy_until = p_i + 1 + int(eb_i)
        g["taken"] = taken
        g["year"] = pd.DatetimeIndex(g.index).year

        # ── режим «как в freqtrade»: каждый год — отдельный прогон, поэтому скользящий
        # квантиль событий стартует заново и первые `pred_min_events` событий года порога
        # не имеют; окно стартовых свечей (`startup_candle_count` 250 баров ≈ 41 день)
        # добавляет в выборку 1–2 события до 1 января.
        per_year_taken: dict[int, int] = {}
        per_year_gate: dict[int, int] = {}
        per_year_r: dict[int, tuple] = {}
        for yr in sorted(g["year"].unique()):
            lo = pd.Timestamp(f"{yr}-01-01", tz="UTC") - pd.Timedelta(hours=4 * 250)
            hi = (pd.Timestamp(f"{yr + 1}-01-01", tz="UTC") if yr != 2026
                  else pd.Timestamp("2026-08-11", tz="UTC"))
            gy = g[(g.index >= lo) & (g.index < hi)].copy()
            thr_y = gy["pred"].rolling(50, min_periods=15).quantile(
                float(args.q) / 100).shift(1)
            gy["enter_y"] = (gy["pred"] < thr_y).fillna(False)
            pos_y = df.index.get_indexer(gy.index)
            busy = -1
            tk = np.zeros(len(gy), dtype=bool)
            for i, (p_i, ent, eb_i) in enumerate(zip(pos_y, gy["enter_y"].to_numpy(),
                                                     gy["exit_bars"].to_numpy())):
                if not ent or not np.isfinite(eb_i):
                    continue
                if p_i + 1 <= busy:
                    continue
                tk[i] = True
                busy = p_i + 1 + int(eb_i)
            gy["taken_y"] = tk
            inside = gy.index >= pd.Timestamp(f"{yr}-01-01", tz="UTC")
            per_year_gate[int(yr)] = int(gy.loc[inside, "enter_y"].sum())
            per_year_taken[int(yr)] = int(gy.loc[inside, "taken_y"].sum())
            sel = gy.loc[inside & gy["taken_y"], "outcome_R"].to_numpy(float)
            sel = sel[np.isfinite(sel)]
            per_year_r[int(yr)] = (round(float(np.sum(sel)), 3),
                                   round(float(np.mean(sel > 0)) * 100, 1) if len(sel) else np.nan,
                                   round(float(np.sum(sel[sel > 0])
                                               / max(-np.sum(sel[sel < 0]), 1e-9)), 3))

        for yr, gy in g.groupby("year"):
            rows.append({"pair": pair, "year": int(yr),
                         "n_base": len(gy),
                         "n_gate": int(gy["enter"].sum()),
                         "n_gate_slot1": int(gy["taken"].sum()),
                         "blocked": int(gy["enter"].sum() - gy["taken"].sum()),
                         "n_gate_ftmode": per_year_gate.get(int(yr), 0),
                         "n_ft_like": per_year_taken.get(int(yr), 0),
                         "sumR_ft_like": per_year_r.get(int(yr), (np.nan,) * 3)[0],
                         "wr_ft_like": per_year_r.get(int(yr), (np.nan,) * 3)[1],
                         "pf_ft_like": per_year_r.get(int(yr), (np.nan,) * 3)[2],
                         "median_exit_bars": round(float(gy.loc[gy["taken"], "exit_bars"].median()), 1),
                         "occupancy": round(float(gy.loc[gy["taken"], "exit_bars"].sum()
                                                  / max(len(df[df.index.year == yr]), 1)), 3)})
    out = pd.DataFrame(rows)
    print(out.to_string(index=False))
    out.to_csv(RUN / "parity_slot_diag.csv", index=False)
    print(f"\nсохранено: {RUN / 'parity_slot_diag.csv'}")


if __name__ == "__main__":
    main()
