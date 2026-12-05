"""
Гипотеза пользователя (15.10.2026): «импульсный стоп» — если цена идёт против позиции на X % за короткое окно (например 10 % за 15 минут или 15 % за час),
это, скорее всего, обвал рынка — закрывать позицию, не дожидаясь стопа 3.5 ATR. Пороги не твёрдые: в % цены, в ATR входа и по перцентилям движений пары.

Проверка «что-если» по готовым сделкам freqtrade (единые результаты m3, 36 пар, ноги из ордеров) и барам 1h (ВПС3, те же данные, что у стенда) и 15m (локально):

    python3 analytics/runs/grid_range/impulse_stop.py --zip "№ 1 К1=<zip>" --zip "№ 6 К6=<zip>" --data1h <dir> [--data15m <dir>] --out <md>

Для каждой сделки и варианта порога ищется первый бар внутри сделки, где неблагоприятное движение за окно w баров (лонг: (close[t−w] − low[t]) / close[t−w];
шорт: (high[t] − close[t−w]) / close[t−w]) ≥ порога. Если такой бар есть и уровень срабатывания ближе стопа (иначе первым сработал бы стоп — без изменений),
сделка закрывается на этом баре: исполнение «по уровню» (цена срабатывания, при гэпе — open бара) и «по закрытию» бара (пессимистично для обвального бара).
В позиции — ноги, исполненные до бара срабатывания, и ноги этого бара с ценой не хуже уровня (их уровни пройдены раньше). P&L ноги = amount × (exit − entry) × сторона
− комиссии обеих сторон − проскальзывание 0.02 % на выходе; фандинг не учитывается (контроль: пересчёт базовой сделки той же формулой против profit_abs).
Пороги: фиксированные % цены {5, 7.5, 10, 15}; k × ATR входа (ATR = |p0 − стоп| / sl) {1, 1.5, 2, 3}; перцентили {99, 99.5, 99.9} движения пары за скользящий год (без заглядывания).
Окна: 1h — {1, 2, 4} бара; 15m — {1, 2, 4} бара (15 / 30 / 60 мин). Метрики: сработавших сделок, их исход в базе (стоп / выход по средней / прочее), Σ базы и Σ с импульсом,
«сэкономлено» (сделки с убытком в базе) и «потеряно» (сделки с прибылью в базе), maxDD по дневному P&L, PF, ΔΣ по годам. Лёгкий расчёт (numpy / pandas), локально.
"""
from __future__ import annotations

import argparse
import os
import sys
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade/analytics/runs/grid_range")
from grid_report import load_zip  # noqa: E402

FEE = 0.0006
SLIP = 0.0002
FIXED = (5.0, 7.5, 10.0, 15.0)
ATRK = (1.0, 1.5, 2.0, 3.0)
PCTS = (0.99, 0.995, 0.999)
WINDOWS = (1, 2, 4)


def load_bars(d: str, pair: str, tf: str) -> Optional[pd.DataFrame]:
    f = os.path.join(d, f"{pair}_USDT_USDT-{tf}-futures.feather")
    if not os.path.exists(f):
        return None
    df = pd.read_feather(f)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.sort_values("date").drop_duplicates("date").reset_index(drop=True)
    return df


def prep_bars(df: pd.DataFrame, tf_minutes: int) -> Dict:
    """Массивы бара и неблагоприятные движения за окна; перцентили за скользящий год (сдвиг на бар — без заглядывания)."""
    t = df["date"].values.astype("datetime64[ns]").astype(np.int64)
    o, h, l, c = (df[k].values.astype(float) for k in ("open", "high", "low", "close"))
    out = {"t": t, "o": o, "h": h, "l": l, "c": c, "mv": {}, "q": {}}
    for w in WINDOWS:
        ref = np.roll(c, w)
        ref[:w] = np.nan
        out["mv"][w] = {1: (ref - l) / ref, -1: (h - ref) / ref}     # лонг: падение к low; шорт: рост к high
        out["ref"] = out.get("ref", {})
        out["ref"][w] = ref
    year = int(365 * 24 * 60 / tf_minutes)
    for side in (1, -1):
        s = pd.Series(out["mv"][1][side])
        out["q"][side] = {p: s.rolling(year, min_periods=year // 2).quantile(p).shift(1).values for p in PCTS}
    return out


def bar_index(t: np.ndarray, ts: int) -> int:
    return int(np.searchsorted(t, ts, side="right") - 1)


def trade_legs(row) -> List[Tuple[int, float, float]]:
    es = "sell" if row["is_short"] else "buy"
    legs = [(int(o["order_filled_timestamp"]) * 1_000_000, float(o["safe_price"]), float(o["amount"]))
            for o in (row.get("orders") or []) if o.get("ft_order_side") == es and o.get("order_filled_timestamp") is not None]
    return sorted(legs)


def pnl_legs(legs: List[Tuple[int, float, float]], exit_px: float, side: int, slip: float) -> float:
    s = 0.0
    for _, px, am in legs:
        s += am * (exit_px - px) * side - FEE * am * (px + exit_px) - slip * am * exit_px
    return s


def simulate(row, B: Dict, tf_ns: int, w: int, thr_kind: str, thr_val: float, atr_frac: float) -> Optional[Tuple[int, float, float, float]]:
    """Первый бар срабатывания внутри сделки → (ts бара, P&L по уровню, P&L по закрытию, порог в долях) или None."""
    side = -1 if row["is_short"] else 1
    legs = trade_legs(row)
    if not legs:
        return None
    t0, t1 = legs[0][0], int(row["close_ts"].value)
    t = B["t"]
    if t0 < int(t[0]) or t1 > int(t[-1]) + tf_ns:                # сделка вне покрытия данных ТФ — не оцениваем
        return None
    i0, i1 = bar_index(t, t0), bar_index(t, t1)
    if i0 < 0 or i1 < i0:
        return None
    mv = B["mv"][w][side][i0:i1 + 1]
    if thr_kind == "pct":
        thr = np.full(len(mv), thr_val / 100.0)
    elif thr_kind == "atr":
        thr = np.full(len(mv), thr_val * atr_frac)
    else:
        thr = B["q"][side][thr_val][i0:i1 + 1]
    hit = np.where(np.isfinite(mv) & np.isfinite(thr) & (mv >= thr))[0]
    if len(hit) == 0:
        return None
    k = i0 + int(hit[0])
    th = float(thr[hit[0]])
    ref = float(B["ref"][w][k])
    trig = ref * (1 - th) if side == 1 else ref * (1 + th)
    stop = float(row["stop_loss_abs"])
    if (side == 1 and stop >= trig) or (side == -1 and stop <= trig):
        return None                                         # стоп ближе уровня срабатывания — первым исполняется стоп, без изменений
    o = float(B["o"][k])
    exit_lvl = min(trig, o) if side == 1 else max(trig, o)  # гэп за уровень — исполнение по open
    exit_cls = float(B["c"][k])
    tb0, tb1 = int(t[k]), int(t[k]) + tf_ns
    in_pos = [lg for lg in legs if lg[0] < tb0 or (tb0 <= lg[0] < tb1 and ((side == 1 and lg[1] >= exit_lvl) or (side == -1 and lg[1] <= exit_lvl)))]
    if not in_pos:
        in_pos = legs[:1]
    return tb0, pnl_legs(in_pos, exit_lvl, side, SLIP), pnl_legs(in_pos, exit_cls, side, SLIP), th


def max_dd_daily(pnl: pd.Series, dates: pd.Series) -> float:
    s = pnl.groupby(pd.to_datetime(dates).dt.floor("D")).sum().sort_index()
    c = s.cumsum()
    return float((c.cummax().clip(lower=0) - c).max())


def pf(x: pd.Series) -> float:
    g, l = x[x > 0].sum(), -x[x < 0].sum()
    return float(g / l) if l > 0 else float("inf")


def run_node(label: str, tr: pd.DataFrame, data: str, tf: str, tf_minutes: int, sl: float, L: List[str]) -> None:
    tf_ns = tf_minutes * 60 * 1_000_000_000
    bars: Dict[str, Dict] = {}
    for p in sorted(tr["pair_s"].unique()):
        df = load_bars(data, p, tf)
        if df is not None:
            bars[p] = prep_bars(df, tf_minutes)
    tr = tr[tr["pair_s"].isin(bars)].copy()
    tr["atr_frac"] = (tr["p0"] - tr["stop_loss_abs"]).abs() / sl / tr["p0"]
    # контроль формулы: база той же формулой против profit_abs − funding
    chk = []
    for _, r in tr.iterrows():
        legs = trade_legs(r)
        if legs:
            chk.append(pnl_legs(legs, float(r["close_rate"]), -1 if r["is_short"] else 1, 0.0) - (float(r["profit_abs"]) - float(r.get("funding_fees") or 0.0)))
    chk = np.array(chk)
    is_mask = (tr["close_ts"] >= "2022-01-01") & (tr["close_ts"] < "2026-01-01")
    base_is = tr.loc[is_mask, "profit_abs"]
    base_sum, base_dd, base_pf = float(base_is.sum()), max_dd_daily(base_is, tr.loc[is_mask, "close_ts"]), pf(base_is)
    # частота порогов вне сделок: доля баров пары с движением ≥ порога (окно 1), медиана по парам
    freq = {}
    for v in FIXED:
        freq[v] = float(np.median([100 * np.nanmean(np.maximum(B["mv"][1][1], B["mv"][1][-1]) >= v / 100) for B in bars.values()]))
    L += [f"## {label} — бары {tf} ({len(tr)} сделок, пар {len(bars)}; IS 2022–2025: Σ {base_sum:+.0f}, maxDD {base_dd:.0f}, PF {base_pf:.2f}; "
          f"контроль формулы: медиана |Δ| {np.median(np.abs(chk)):.2f} USDT, p95 {np.quantile(np.abs(chk), .95):.2f})", "",
          f"Доля баров {tf} с движением ≥ порога за один бар (медиана по парам): " + ", ".join(f"{v:g} % → {freq[v]:.3f} %" for v in FIXED), "",
          "| порог | окно | сработало сделок | из них в базе: стоп / средняя / прочее | Σ базы (сраб.) | Σ по уровню | Σ по закрытию | ΔΣ IS по уровню | сэкономлено / потеряно (по уровню) | "
          "maxDD IS база → по уровню | PF база → по уровню | ΔΣ по годам 22 / 23 / 24 / 25 | 2026 Δ |",
          "|---|---:|---:|---|---:|---:|---:|---:|---|---|---|---|---:|"]
    variants: List[Tuple[str, str, float]] = [(f"{v:g} % цены", "pct", v) for v in FIXED] + [(f"{k:g} × ATR входа", "atr", k) for k in ATRK] + \
        [(f"перц. {100 * p:g} за год", "q", p) for p in PCTS]
    for name, kind, val in variants:
        for w in WINDOWS:
            if kind == "q" and w != 1:
                continue
            res = {}
            for idx, r in tr.iterrows():
                sim = simulate(r, bars[r["pair_s"]], tf_ns, w, kind, val, float(r["atr_frac"]))
                if sim is not None:
                    res[idx] = sim
            if not res:
                L.append(f"| {name} | {w} | 0 | — | | | | 0 | | | | | |")
                continue
            idxs = list(res)
            sub = tr.loc[idxs]
            lvl = pd.Series({i: res[i][1] for i in idxs})
            cls = pd.Series({i: res[i][2] for i in idxs})
            new_close = pd.Series({i: pd.Timestamp(res[i][0], unit="ns", tz="UTC") for i in idxs})
            pnl_new = tr["profit_abs"].copy()
            pnl_new.loc[idxs] = lvl
            close_new = tr["close_ts"].copy()
            close_new.loc[idxs] = new_close
            m_new = (close_new >= "2022-01-01") & (close_new < "2026-01-01")
            new_sum = float(pnl_new[m_new].sum())
            new_dd = max_dd_daily(pnl_new[m_new], close_new[m_new])
            new_pf = pf(pnl_new[m_new])
            reasons = sub["exit_reason"].value_counts()
            n_stop, n_mean = int(reasons.get("stop_loss", 0)), int(reasons.get("mean", 0))
            d = lvl - sub["profit_abs"]
            saved = float(d[sub["profit_abs"] < 0].sum())
            lost = float(d[sub["profit_abs"] >= 0].sum())
            yrs = []
            for y in (2022, 2023, 2024, 2025):
                yb = tr.loc[(tr["close_ts"].dt.year == y), "profit_abs"].sum()
                yn = pnl_new[close_new.dt.year == y].sum()
                yrs.append(f"{yn - yb:+.0f}")
            d26 = pnl_new[close_new.dt.year == 2026].sum() - tr.loc[tr["close_ts"].dt.year == 2026, "profit_abs"].sum()
            sub_is = is_mask.loc[idxs]
            L.append(f"| {name} | {w} | {len(sub)} | {n_stop} / {n_mean} / {len(sub) - n_stop - n_mean} | {sub['profit_abs'].sum():+.0f} | {lvl.sum():+.0f} | {cls.sum():+.0f} | "
                     f"**{new_sum - base_sum:+.0f}** | {saved:+.0f} / {lost:+.0f} | {base_dd:.0f} → {new_dd:.0f} | {base_pf:.2f} → {new_pf:.2f} | {' / '.join(yrs)} | {d26:+.0f} |")
    L.append("")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", action="append", required=True, help="метка=путь к zip")
    ap.add_argument("--data1h", required=True)
    ap.add_argument("--data15m", default="")
    ap.add_argument("--sl", type=float, default=3.5)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    L: List[str] = ["# Импульсный стоп (гипотеза пользователя 15.10.2026): что-если по сделкам freqtrade m3 (36 пар, плечо 3, стейк 100 на ногу)", "",
                    "Срабатывание — первый бар внутри сделки с движением против позиции за окно w баров ≥ порога; если уровень срабатывания дальше стопа, первым исполняется стоп "
                    "(без изменений). Исполнение «по уровню» — цена срабатывания (при гэпе — open бара) с проскальзыванием 0.02 %; «по закрытию» — close бара срабатывания. "
                    "Ноги — из ордеров freqtrade; комиссия 0.06 % × 2; фандинг не учитывается. Σ и maxDD — IS 2022–2025 по дате закрытия; «сэкономлено» — ΔP&L сделок, убыточных "
                    "в базе; «потеряно» — ΔP&L сделок, прибыльных в базе. Новых входов после раннего выхода не моделируется (пара освобождается раньше — в пользу варианта).", ""]
    for spec in a.zip:
        label, path = spec.split("=", 1)
        tr, _ = load_zip(path)
        tr["pair_s"] = tr["pair"].str.split("/").str[0]
        tr["p0"] = tr.apply(lambda r: trade_legs(r)[0][1] if trade_legs(r) else r["open_rate"], axis=1)
        run_node(label, tr, a.data1h, "1h", 60, a.sl, L)
        if a.data15m:
            run_node(label, tr, a.data15m, "15m", 15, a.sl, L)
    text = "\n".join(L)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
