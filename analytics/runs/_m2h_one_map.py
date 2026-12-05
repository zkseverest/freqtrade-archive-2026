"""
Ветка MACross-2H — КАРТА ЭДЖА В РЕЖИМЕ «ОДНА ПОЗИЦИЯ» (решение пользователя 04.09.2026:
«делай всё — прогони как можно больше пар и вариантов»).

ЗАЧЕМ. §5.1 журнала: карта §24.3 открывает сделку на каждом кресте, бот держит одну
позицию на пару — и режим «одна позиция» (one) воспроизводит стенд freqtrade по числу
сделок в каждой ячейке (0.93–1.03). Версии таблицы §0 были отобраны в режиме all, то есть
для набора сделок, которого бот не торгует. Здесь тот же перебор строится заново в режиме
one — по ВСЕМ парам с 2h-данными и полной сетке, включая горизонт в СВЕЧАХ.

ЧТО СЧИТАЕТСЯ. Для пары × креста {5/20, 8/34, 10/50, 20/100} × SL {0.75, 1, 1.5, 2, 2.5, 3}
× TP {1, 1.5, 2, 3, 4, 5, 6} (TP ≥ SL) × горизонт {12, 24, 48, 96} свечей:
  · симуляция барьеров 1:1 с меткой `ma_cross_outcome` (вход open[t+1], ATR14 бара t,
    first-hit по high/low, одновременное касание = SL, таймаут по close, издержки 0.12 %);
  · режим one: крест пропускается, если предыдущая ВЗЯТАЯ сделка закрылась не раньше бара
    входа (позиция открыта или закрывается на баре входа — паритет с `confirm_trade_entry`);
  · USDT по §24.3: R × 300 × sl_mult × ATR14[t] / close[t];
  · по годам: n, sumR, pf_r, wr, usdt, pf_usdt — формат карты edge_map + колонки usdt,
    чтобы `_m2h_antifit.py` (skip-1, перестановочный тест) применялся без переделки.
Выход: `one_map_by_year.csv` (все ячейки) и `one_map_best.csv` — лучшая версия пары по
Σusdt IS 2022–2025 + топ-5 версий на пару (для skip-1 и выбора).

ЗАПУСК (только VPS-2, docker, ~6 воркеров)
  python3 analytics/runs/_m2h_one_map.py --data-dir /data/binance/futures \
      --out /freqtrade/analytics/runs/m2h/one_map --workers 6
"""
from __future__ import annotations

import argparse
import sys
from multiprocessing import Pool
from pathlib import Path

import numpy as np
import pandas as pd

_ROOT = Path(__file__).resolve().parents[2]
for _p in (str(_ROOT), str(_ROOT / "analytics")):
    if _p not in sys.path:
        sys.path.insert(0, _p)

from signals._ma_cross_core import atr as ma_atr, cross_dir  # noqa: E402

STAKE_X_LEV: float = 300.0
COST_FRAC: float = 0.0012
IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
CROSSES: tuple[tuple[int, int], ...] = ((5, 20), (8, 34), (10, 50), (20, 100))
SLS: tuple[float, ...] = (0.75, 1.0, 1.5, 2.0, 2.5, 3.0)
TPS: tuple[float, ...] = (1.0, 1.5, 2.0, 3.0, 4.0, 5.0, 6.0)
HB: tuple[int, ...] = (12, 24, 48, 96)            # горизонт в свечах 2h = 1/2/4/8 суток
BARS_PER_DAY: int = 12


def pf(x: np.ndarray) -> float:
    """Profit factor по знаку значений."""
    pos, neg = float(np.sum(x[x > 0])), float(-np.sum(x[x < 0]))
    return pos / neg if neg > 0 else (float("inf") if pos > 0 else float("nan"))


def load(data_dir: Path, pair: str) -> pd.DataFrame:
    """Feather пары 2h: индекс date, дедуп, сортировка."""
    p = data_dir / f"{pair}_USDT_USDT-2h-futures.feather"
    df = pd.read_feather(p).set_index("date")
    return df[~df.index.duplicated(keep="first")].sort_index()


def simulate_one(ev: np.ndarray, cdir: np.ndarray, op: np.ndarray, cl: np.ndarray,
                 hi_all: np.ndarray, lo_all: np.ndarray, a: np.ndarray, years: np.ndarray,
                 sl_m: float, tp_m: float, horizon: int) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Режим one для одной версии: (год, R, USDT) по взятым сделкам.

    `ev` — индексы баров с крестом (общие для всех барьеров креста), цикл только по ним.
    """
    n = len(op)
    rr = tp_m / sl_m
    yrs, rs, us = [], [], []
    last_exit = -1
    for t in ev:
        if t + 1 <= last_exit or t >= n - horizon - 1:
            continue
        risk = sl_m * a[t]
        if not np.isfinite(risk) or risk <= 0:
            continue
        d = cdir[t]
        entry = op[t + 1]
        cost_r = COST_FRAC * entry / risk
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
            r, last_exit = rr - cost_r, t + 1 + tp_i
        elif sl_i <= horizon:
            r, last_exit = -1.0 - cost_r, t + 1 + sl_i
        else:
            r, last_exit = float(np.clip(end_r, -1.0, rr)) - cost_r, t + horizon
        yrs.append(years[t])
        rs.append(r)
        us.append(r * STAKE_X_LEV * sl_m * a[t] / cl[t])
    return np.asarray(yrs, int), np.asarray(rs, float), np.asarray(us, float)


def run_pair(args: tuple[str, str, tuple[int, ...], tuple[tuple[int, int], ...], tuple[str, ...]]) -> list[dict]:
    """Все версии одной пары (вызов из пула процессов).

    Горизонты, кресты и типы средних передаются аргументом: при старте пула методом spawn/forkserver
    (дефолт Python ≥ 3.14) рабочие процессы заново импортируют модуль, и глобальные, изменённые в
    main(), теряются (06.09.2026: `--hb 6,18` дал карту с 12/24/48/96).
    07.09.2026 (фабрика v2, этап 0): оси `kinds` {ema, sma, wma} и крест 10/40 (временной эквивалент
    4h e5/20); колонка `kind` в выходе, `cross` = "e8/34" для ema и "s8/34"/"w8/34" для sma/wma."""
    pair, data_dir, hb_list, crosses, kinds = args
    df = load(Path(data_dir), pair)
    op, cl = df["open"].to_numpy(float), df["close"].to_numpy(float)
    hi_all, lo_all = df["high"].to_numpy(float), df["low"].to_numpy(float)
    a = ma_atr(df).to_numpy(float)
    years = df.index.year.to_numpy()
    rows: list[dict] = []
    for kind in kinds:
        for sp, lp in crosses:
            cdir = cross_dir(df, sp, lp, kind).to_numpy(float)
            ev = np.flatnonzero(cdir != 0)
            for sl_m in SLS:
                for tp_m in TPS:
                    if tp_m < sl_m:
                        continue
                    for hb in hb_list:
                        y, r, u = simulate_one(ev, cdir, op, cl, hi_all, lo_all, a, years,
                                               sl_m, tp_m, hb)
                        for yr in np.unique(y):
                            m = y == yr
                            rows.append({"pair": pair, "tf": "2h", "kind": kind,
                                         "cross": f"{kind[0]}{sp}/{lp}",
                                         "sl": sl_m, "tp": tp_m, "hd": hb / BARS_PER_DAY, "hb": hb,
                                     "year": int(yr), "n": int(m.sum()),
                                     "sumR": round(float(r[m].sum()), 2),
                                     "pf_r": round(pf(r[m]), 3),
                                     "wr": round(float((r[m] > 0).mean()), 4),
                                     "usdt": round(float(u[m].sum()), 1),
                                     "pf_usdt": round(pf(u[m]), 3)})
    print(f"{pair}: готово ({len(df)} баров, строк {len(rows)})", flush=True)
    return rows


def main() -> None:
    ap = argparse.ArgumentParser(description="MACross-2H: карта эджа в режиме одной позиции")
    ap.add_argument("--data-dir", dest="data_dir", default="/data/binance/futures")
    ap.add_argument("--pairs", default="", help="через запятую; пусто — все *-2h-futures.feather")
    ap.add_argument("--min-history", dest="min_history", default="2022-07-01")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/one_map")
    ap.add_argument("--workers", type=int, default=6)
    # 06.09.2026 (§22.2, переотбор SL/TP под короткий барьер): горизонты можно задать явно,
    # например `--hb 6,18` — досчёт карты для 12 и 36 часов без пересчёта готовых 12/24/48/96
    ap.add_argument("--hb", default="", help="горизонты в свечах через запятую; пусто — 12,24,48,96")
    ap.add_argument("--crosses", default="", help="кресты short/long через запятую, напр. 5/20,8/34,10/40,10/50,20/100; пусто — 4 креста v1")
    ap.add_argument("--kinds", default="ema", help="типы средних через запятую: ema,sma,wma")
    args = ap.parse_args()
    hb_list: tuple[int, ...] = tuple(int(x) for x in args.hb.split(",")) if args.hb else HB
    crosses: tuple[tuple[int, int], ...] = (tuple(tuple(int(v) for v in c.split("/")) for c in args.crosses.split(","))
                                            if args.crosses else CROSSES)
    kinds: tuple[str, ...] = tuple(k.strip() for k in args.kinds.split(",")) if args.kinds else ("ema",)
    print(f"горизонты (свечей): {hb_list}; кресты: {crosses}; типы средних: {kinds}", flush=True)

    data_dir, out = Path(args.data_dir), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    if args.pairs:
        pairs = [p.strip() for p in args.pairs.split(",")]
    else:
        pairs = sorted(f.name.split("_")[0] for f in data_dir.glob("*-2h-futures.feather"))
    min_hist = pd.Timestamp(args.min_history, tz="UTC")
    keep = []
    for p in pairs:
        first = pd.read_feather(data_dir / f"{p}_USDT_USDT-2h-futures.feather", columns=["date"])["date"].min()
        if pd.Timestamp(first) <= min_hist:
            keep.append(p)
        else:
            print(f"{p}: история с {str(first)[:10]} — пропуск", flush=True)
    print(f"пар в работе: {len(keep)}", flush=True)

    with Pool(args.workers) as pool:
        parts = pool.map(run_pair, [(p, str(data_dir), hb_list, crosses, kinds) for p in keep])
    t = pd.DataFrame([r for part in parts for r in part])
    t.to_csv(out / "one_map_by_year.csv", index=False)

    # ── сводка: Σ по IS 2022–2025 на версию, лучшая и топ-5 на пару
    keys = ["pair", "tf", "kind", "cross", "sl", "tp", "hd", "hb"]
    is_t = t[t.year.isin(IS_YEARS)]
    g = (is_t.groupby(keys)
         .agg(years=("year", "nunique"), n_is=("n", "sum"), n_min=("n", "min"),
              usdt_is=("usdt", "sum"), pf_usdt_min=("pf_usdt", "min"),
              pf_usdt_med=("pf_usdt", "median"), sumR_is=("sumR", "sum"),
              pf_r_min=("pf_r", "min"))
         .reset_index())
    g["n_per_year"] = (g.n_is / len(IS_YEARS)).round(0)
    info = (t[t.year.isin((2021, 2026))].pivot_table(index=keys, columns="year", values="usdt",
                                                     aggfunc="sum")
            .rename(columns={2021: "usdt_2021", 2026: "usdt_2026"}).reset_index())
    g = g.merge(info, on=keys, how="left")
    g = g[g.years == len(IS_YEARS)]
    g["rank"] = g.groupby("pair")["usdt_is"].rank(ascending=False, method="first")
    top = g[g["rank"] <= 5].sort_values(["pair", "rank"])
    top.to_csv(out / "one_map_top5.csv", index=False)
    best = top[top["rank"] == 1].sort_values("usdt_is", ascending=False)
    best.to_csv(out / "one_map_best.csv", index=False)
    cols = ["pair", "cross", "sl", "tp", "hb", "n_per_year", "n_min", "usdt_is", "pf_usdt_min",
            "pf_usdt_med", "usdt_2021", "usdt_2026"]
    print("\n=== лучшая версия на пару в режиме one (Σusdt IS 2022–2025) ===")
    print(best[cols].to_string(index=False))
    print(f"\nверсий всего: {len(g)}; CSV: {out}")


if __name__ == "__main__":
    main()
