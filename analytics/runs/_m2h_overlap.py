"""
Ветка MACross-2H — проверка гипотезы перекрытий (запрос пользователя 04.09.2026):
«одна ставка» против «ставка при каждом пересечении», горизонт — в СВЕЧАХ.

ЗАЧЕМ. Стенд freqtrade (M1b) берёт ~половину сделок карты эджа §24.3. Гипотеза: карта
открывает сделку на каждом кресте, даже когда предыдущая не закрыта, а бот держит одну
позицию на пару. Проверяется на ОДНОМ инструменте (та же симуляция, что в метке
`ma_cross_outcome`, с баром выхода), двумя режимами:
  all — сделка на каждом кресте (как карта эджа; при h=96 обязан дать 30/30 с CSV §0);
  one — одна позиция: крест пропускается, если предыдущая сделка закрылась не раньше
        бара входа (т.е. позиция открыта либо закрывается на баре входа — паритет
        с `confirm_trade_entry`: запрет входа на баре выхода).
Горизонт задаётся в свечах: {24, 48, 96} = 2/4/8 суток на 2h. Версии таблицы §0 = 96.

ВЫХОД. По годам: N и ΣUSDT (формула §24.3) для all/one × горизонтов, рядом — числа стенда
freqtrade из `m1b_cells_detail1h.csv` (батч m2h2) для той же пары/года.

ЗАПУСК (VPS-2)
  python3 analytics/runs/_m2h_overlap.py --data-dir /data/binance/futures \
      --stand /freqtrade/analytics/runs/m2h/m1b/m1b_cells_detail1h.csv --out <dir>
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

from signals._ma_cross_core import atr as ma_atr, cross_dir  # noqa: E402

STAKE_X_LEV: float = 300.0
IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
HORIZONS: tuple[int, ...] = (24, 48, 96)          # свечей 2h = 2 / 4 / 8 суток

CONTROL: list[dict] = [
    {"pair": "ATOM", "short": 5, "long": 20, "sl": 2.5, "tp": 5.0},
    {"pair": "DOT", "short": 5, "long": 20, "sl": 1.5, "tp": 6.0},
    {"pair": "XLM", "short": 10, "long": 50, "sl": 2.0, "tp": 6.0},
    {"pair": "AVAX", "short": 8, "long": 34, "sl": 2.0, "tp": 6.0},
    {"pair": "AAVE", "short": 20, "long": 100, "sl": 0.75, "tp": 6.0},
]


def load(data_dir: Path, pair: str, tf: str = "2h") -> pd.DataFrame:
    """Feather пары: индекс date, дедуп, сортировка."""
    p = data_dir / f"{pair}_USDT_USDT-{tf}-futures.feather"
    df = pd.read_feather(p).set_index("date")
    return df[~df.index.duplicated(keep="first")].sort_index()


def simulate(df: pd.DataFrame, spec: dict, horizon: int,
             cost_frac: float = 0.0012) -> pd.DataFrame:
    """Все сделки по крестам: бар сигнала, бар выхода, исход в R и USDT.

    Логика барьеров 1:1 с `ma_cross_outcome.compute` (вход open[t+1], ATR14 бара t,
    first-hit по high/low, при одновременном касании — SL, таймаут по close[t+horizon]);
    добавлен только индекс бара выхода — он нужен режиму «одна позиция».
    """
    n = len(df)
    op = df["open"].to_numpy(float)
    cl = df["close"].to_numpy(float)
    hi_all = df["high"].to_numpy(float)
    lo_all = df["low"].to_numpy(float)
    a = ma_atr(df).to_numpy(float)
    cdir = cross_dir(df, spec["short"], spec["long"], "ema").to_numpy(float)
    sl_m, tp_m = spec["sl"], spec["tp"]
    rr = tp_m / sl_m
    rows = []
    for t in range(n - horizon - 1):
        d = cdir[t]
        if d == 0.0:
            continue
        risk = sl_m * a[t]
        if not np.isfinite(risk) or risk <= 0:
            continue
        entry = op[t + 1]
        cost_r = cost_frac * entry / risk
        hi = hi_all[t + 1: t + 1 + horizon]
        lo = lo_all[t + 1: t + 1 + horizon]
        if d > 0:
            tp_hits, sl_hits = hi >= entry + tp_m * a[t], lo <= entry - risk
            end_r = (cl[t + horizon] - entry) / risk
        else:
            tp_hits, sl_hits = lo <= entry - tp_m * a[t], hi >= entry + risk
            end_r = (entry - cl[t + horizon]) / risk
        tp_i = int(np.argmax(tp_hits)) if tp_hits.any() else horizon + 1
        sl_i = int(np.argmax(sl_hits)) if sl_hits.any() else horizon + 1
        if tp_i < sl_i:
            r, exit_idx = rr - cost_r, t + 1 + tp_i
        elif sl_i <= horizon:
            r, exit_idx = -1.0 - cost_r, t + 1 + sl_i
        else:
            r, exit_idx = float(np.clip(end_r, -1.0, rr)) - cost_r, t + horizon
        rows.append({"t": t, "exit": exit_idx, "year": int(df.index[t].year), "r": r,
                     "usdt": r * STAKE_X_LEV * sl_m * a[t] / cl[t]})
    return pd.DataFrame(rows)


def one_position(trades: pd.DataFrame) -> pd.DataFrame:
    """Оставляет только сделки, которые взял бы бот с одной позицией на пару.

    Крест на баре t (вход на t+1) пропускается, если предыдущая взятая сделка закрылась
    на баре ≥ t+1: позиция ещё открыта, либо закрывается на баре входа (запрет входа
    на баре выхода — `confirm_trade_entry` движка)."""
    keep, last_exit = [], -1
    for rec in trades.itertuples(index=False):
        if rec.t + 1 <= last_exit:
            continue
        keep.append(rec)
        last_exit = rec.exit
    return pd.DataFrame(keep, columns=trades.columns)


def by_year(tr: pd.DataFrame) -> pd.DataFrame:
    """N и ΣUSDT по годам."""
    if tr.empty:
        return pd.DataFrame(columns=["year", "n", "usdt"])
    g = tr.groupby("year").agg(n=("r", "size"), usdt=("usdt", "sum")).reset_index()
    g["usdt"] = g["usdt"].round()
    return g


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: одна позиция vs каждое пересечение")
    ap.add_argument("--data-dir", dest="data_dir", default="/data/binance/futures")
    ap.add_argument("--stand", default="/freqtrade/analytics/runs/m2h/m1b/m1b_cells_detail1h.csv")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/overlap")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    stand = pd.read_csv(args.stand)[["pair", "year", "n", "usdt", "n_map", "usdt_map"]]
    stand = stand.rename(columns={"n": "n_stand", "usdt": "usdt_stand"})
    stand["usdt_stand"] = stand["usdt_stand"].round()

    parts = []
    for spec in CONTROL:
        df = load(Path(args.data_dir), spec["pair"])
        for h in HORIZONS:
            tr_all = simulate(df, spec, h)
            tr_one = one_position(tr_all)
            ya = by_year(tr_all).rename(columns={"n": "n_all", "usdt": "usdt_all"})
            yo = by_year(tr_one).rename(columns={"n": "n_one", "usdt": "usdt_one"})
            m = ya.merge(yo, on="year", how="outer")
            m.insert(0, "h", h)
            m.insert(0, "pair", spec["pair"])
            parts.append(m)
    res = pd.concat(parts, ignore_index=True)
    res = res.merge(stand, on=["pair", "year"], how="left")
    res.to_csv(out / "overlap_by_year.csv", index=False)

    # самопроверка: режим all при h=96 обязан совпасть с картой эджа (CSV §0) по N и USDT
    chk = res[(res.h == 96) & res.n_map.notna()]
    ok = int(((chk.n_all == chk.n_map) & ((chk.usdt_all - chk.usdt_map).abs() <= 1)).sum())
    print(f"самопроверка all@96 против карты §0: {ok}/{len(chk)} ячеек совпали")

    print("\n=== h = 96 (версии таблицы §0): каждое пересечение / одна позиция / стенд freqtrade ===")
    c96 = res[res.h == 96].copy()
    c96["one/all"] = (c96.n_one / c96.n_all).round(2)
    c96["stand/one"] = (c96.n_stand / c96.n_one).round(2)
    print(c96[["pair", "year", "n_all", "n_one", "n_stand", "one/all", "stand/one",
               "usdt_all", "usdt_one", "usdt_stand"]].to_string(index=False))

    print("\n=== Σ IS 2022–2025 по горизонтам (свечей): режим one — что берёт бот ===")
    is_ = res[res.year.isin(IS_YEARS)]
    piv = (is_.groupby(["pair", "h"])
           .agg(n_all=("n_all", "sum"), n_one=("n_one", "sum"),
                usdt_all=("usdt_all", "sum"), usdt_one=("usdt_one", "sum"))
           .reset_index())
    st = (stand[stand.year.isin(IS_YEARS)].groupby("pair")
          .agg(n_stand=("n_stand", "sum"), usdt_stand=("usdt_stand", "sum")).reset_index())
    piv = piv.merge(st, on="pair", how="left")
    piv["n_one/yr"] = (piv.n_one / len(IS_YEARS)).round(0)
    print(piv[["pair", "h", "n_all", "n_one", "n_one/yr", "n_stand", "usdt_all", "usdt_one",
               "usdt_stand"]].to_string(index=False))
    piv.to_csv(out / "overlap_is_by_h.csv", index=False)
    print(f"\nCSV: {out}")


if __name__ == "__main__":
    main()
