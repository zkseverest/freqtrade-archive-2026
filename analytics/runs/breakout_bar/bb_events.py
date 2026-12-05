#!/usr/bin/env python3
"""
BreakoutBar — событийная ступень 0: «бар закрылся за экстремумом N баров → ход ≥ 1 ATR».

Определения — журнал `user-data-ai/strategies/BreakoutBar_Research.md` §1 (пре-регистрация).
Считает на ТФ 4h (биржевые свечи) и 3h (ресэмпл из 1h, привязка к 00:00 UTC) для списка пар:
  • события лонг / шорт по N ∈ {1, 5, 20};
  • метрики на событие: race(+1/−1, H), race(+1/−0.5, H), P(MFE ≥ 1 ATR), ход нетто через H, MFE / MAE;
  • плацебо — случайные бары того же года и той же стороны, 200 розыгрышей (p50 / p95);
  • сводки: пул (ТФ × N × сторона × год), пара × год (N = 1, H = 8), гейт §2.

Запуск (ВПС2, контейнер freqtrade с pandas):
  python3 bb_events.py --data-dir /freqtrade/runs/grid_m7/data/binance/futures \
      --out /freqtrade/runs/breakout_bar/out --pairs BTC ETH SOL BNB XRP DOGE AVAX LINK LTC ZEC
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd

COST_RT = 0.0012          # издержки за круг, доля цены
ATR_N = 14                # окно ATR (среднее TR, как FeatureSources §9.2)
HORIZONS = (8, 24)        # баров вперёд
N_AXIS = (1, 5, 20)       # окно экстремума
N_PLACEBO = 200
SEED = 42
IS_YEARS = (2022, 2023, 2024, 2025)
ALL_YEARS = (2022, 2023, 2024, 2025, 2026)


def load_tf(data_dir: Path, pair: str, tf: str) -> pd.DataFrame:
    """Загрузка свечей: 4h — родной файл, 3h — ресэмпл из 1h с привязкой к 00:00 UTC."""
    if tf == "4h":
        df = pd.read_feather(data_dir / f"{pair}_USDT_USDT-4h-futures.feather")
    elif tf == "3h":
        h1 = pd.read_feather(data_dir / f"{pair}_USDT_USDT-1h-futures.feather")
        h1 = h1.set_index("date").sort_index()
        df = h1.resample("3h", origin="start_day", label="left", closed="left").agg(
            {"open": "first", "high": "max", "low": "min", "close": "last", "volume": "sum"}
        ).dropna(subset=["open"]).reset_index()
    else:
        raise ValueError(tf)
    df = df.sort_values("date").reset_index(drop=True)
    return df[["date", "open", "high", "low", "close", "volume"]]


def add_atr(df: pd.DataFrame) -> pd.DataFrame:
    """ATR = среднее TR за ATR_N баров (без сглаживания Уайлдера)."""
    pc = df["close"].shift(1)
    tr = pd.concat([df["high"] - df["low"], (df["high"] - pc).abs(), (df["low"] - pc).abs()], axis=1).max(axis=1)
    df["atr"] = tr.rolling(ATR_N).mean()
    return df


def forward_metrics(df: pd.DataFrame, hmax: int) -> Dict[str, np.ndarray]:
    """
    Для каждого бара t (вход по open[t+1], ATR бара t) — метрики пути за h баров, обе стороны.
    Возвращает словарь массивов длины len(df) (NaN там, где пути не хватает).
    """
    n = len(df)
    o = df["open"].to_numpy(float)
    hi = df["high"].to_numpy(float)
    lo = df["low"].to_numpy(float)
    cl = df["close"].to_numpy(float)
    atr = df["atr"].to_numpy(float)
    entry = np.full(n, np.nan)
    entry[:-1] = o[1:]
    cost_atr = COST_RT * entry / atr                       # издержки в ATR

    out: Dict[str, np.ndarray] = {}
    for side, sgn in (("long", 1.0), ("short", -1.0)):
        # бегущие MFE / MAE в ATR и индикаторы первого касания
        mfe = np.full(n, -np.inf)
        mae = np.full(n, -np.inf)
        hit_up_bar = np.full(n, np.inf)      # номер бара первого касания +1 ATR
        hit_dn1_bar = np.full(n, np.inf)     # −1 ATR
        hit_dn05_bar = np.full(n, np.inf)    # −0.5 ATR
        same_bar_both1 = np.zeros(n, bool)   # +1 и −1 в одном баре (при первом касании +1)
        same_bar_both05 = np.zeros(n, bool)
        for h in range(1, hmax + 1):
            idx = np.arange(0, n - h)        # бар t, путь до t+h
            fav = sgn * ((hi if sgn > 0 else lo)[idx + h] - entry[idx]) / atr[idx]
            adv = sgn * (entry[idx] - (lo if sgn > 0 else hi)[idx + h]) / atr[idx]
            mfe[idx] = np.maximum(mfe[idx], fav)
            mae[idx] = np.maximum(mae[idx], adv)
            up_now = (fav >= 1.0) & (hit_up_bar[idx] == np.inf)
            dn1_now = (adv >= 1.0) & (hit_dn1_bar[idx] == np.inf)
            dn05_now = (adv >= 0.5) & (hit_dn05_bar[idx] == np.inf)
            # оба уровня в одном баре при первом касании +1 → консервативно проигрыш
            same_bar_both1[idx[up_now & (adv >= 1.0)]] = True
            same_bar_both05[idx[up_now & (adv >= 0.5)]] = True
            hit_up_bar[idx[up_now]] = h
            hit_dn1_bar[idx[dn1_now]] = h
            hit_dn05_bar[idx[dn05_now]] = h
            if h in HORIZONS:
                net = sgn * (cl[idx + h] - entry[idx]) / atr[idx] - cost_atr[idx]
                arr = np.full(n, np.nan); arr[idx] = net
                out[f"{side}_net_{h}"] = arr
                arr = np.full(n, np.nan); arr[idx] = mfe[idx]
                out[f"{side}_mfe_{h}"] = arr
                arr = np.full(n, np.nan); arr[idx] = mae[idx]
                out[f"{side}_mae_{h}"] = arr
                # race +1 / −1: +1 раньше −1 и не в одном баре, в пределах h
                r1 = (hit_up_bar <= h) & (hit_up_bar < hit_dn1_bar) & ~same_bar_both1
                r05 = (hit_up_bar <= h) & (hit_up_bar < hit_dn05_bar) & ~same_bar_both05
                valid = np.zeros(n, bool); valid[idx] = True
                arr = np.full(n, np.nan); arr[valid] = r1[valid].astype(float)
                out[f"{side}_race1_{h}"] = arr
                arr = np.full(n, np.nan); arr[valid] = r05[valid].astype(float)
                out[f"{side}_race05_{h}"] = arr
                arr = np.full(n, np.nan); arr[valid] = (hit_up_bar[valid] <= h).astype(float)
                out[f"{side}_mfe1_{h}"] = arr
    return out


def events(df: pd.DataFrame, n_win: int) -> Tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Маски событий лонг / шорт и сила пробоя в ATR (по стороне)."""
    hi_prev = df["high"].shift(1).rolling(n_win).max()
    lo_prev = df["low"].shift(1).rolling(n_win).min()
    long_m = (df["close"] > hi_prev).to_numpy(bool)
    short_m = (df["close"] < lo_prev).to_numpy(bool)
    strength = np.where(long_m, (df["close"] - hi_prev) / df["atr"],
                        np.where(short_m, (lo_prev - df["close"]) / df["atr"], np.nan))
    return long_m, short_m, strength


METRIC_COLS = [f"{m}_{h}" for h in HORIZONS for m in ("race1", "race05", "mfe1", "net", "mfe", "mae")]


def summarize(fm: Dict[str, np.ndarray], side: str, idx: np.ndarray) -> Dict[str, float]:
    """Средние метрик по индексам событий (медианы для mfe/mae)."""
    res: Dict[str, float] = {"N": float(len(idx))}
    for h in HORIZONS:
        for m in ("race1", "race05", "mfe1", "net"):
            v = fm[f"{side}_{m}_{h}"][idx]
            res[f"{m}_{h}"] = float(np.nanmean(v)) if len(v) else np.nan
        for m in ("mfe", "mae"):
            v = fm[f"{side}_{m}_{h}"][idx]
            res[f"{m}_{h}"] = float(np.nanmedian(v)) if len(v) else np.nan
    return res


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data-dir", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pairs", nargs="+", required=True)
    ap.add_argument("--tfs", nargs="+", default=["4h", "3h"])
    ap.add_argument("--n-placebo", type=int, default=N_PLACEBO)
    args = ap.parse_args()
    data_dir, out = Path(args.data_dir), Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(SEED)
    hmax = max(HORIZONS)

    rows: List[dict] = []            # события: пара, ТФ, N, сторона, год, метрики
    placebo_rows: List[dict] = []    # плацебо: пара, ТФ, сторона, год, розыгрыш, метрики (не зависит от N — только от числа событий)
    allbars_rows: List[dict] = []    # контроль «все бары»
    ev_detail: List[pd.DataFrame] = []

    for tf in args.tfs:
        for pair in args.pairs:
            df = add_atr(load_tf(data_dir, pair, tf))
            df["year"] = df["date"].dt.year
            fm = forward_metrics(df, hmax)
            years = df["year"].to_numpy()
            valid_path = ~np.isnan(fm["long_net_8"]) & ~np.isnan(df["atr"].to_numpy())
            for side in ("long", "short"):
                for y in ALL_YEARS:
                    ymask = (years == y) & valid_path
                    if ymask.sum() == 0:
                        continue
                    yi = np.flatnonzero(ymask)
                    s = summarize(fm, side, yi); s.update(pair=pair, tf=tf, side=side, year=y)
                    allbars_rows.append(s)
            for n_win in N_AXIS:
                long_m, short_m, strength = events(df, n_win)
                for side, mask in (("long", long_m), ("short", short_m)):
                    for y in ALL_YEARS:
                        ev_idx = np.flatnonzero(mask & (years == y) & valid_path)
                        if len(ev_idx) == 0:
                            continue
                        s = summarize(fm, side, ev_idx)
                        s.update(pair=pair, tf=tf, n=n_win, side=side, year=y)
                        rows.append(s)
                        det = pd.DataFrame({"pair": pair, "tf": tf, "n": n_win, "side": side, "year": y,
                                            "date": df["date"].to_numpy()[ev_idx], "strength": strength[ev_idx]})
                        for h in HORIZONS:
                            for m in ("race1", "race05", "mfe1", "net"):
                                det[f"{m}_{h}"] = fm[f"{side}_{m}_{h}"][ev_idx]
                        ev_detail.append(det)
                        if n_win == 1:
                            # плацебо: случайные бары того же года, то же число, та же сторона
                            pool = np.flatnonzero((years == y) & valid_path)
                            for k in range(args.n_placebo):
                                ri = rng.choice(pool, size=len(ev_idx), replace=True)
                                ps = summarize(fm, side, ri)
                                ps.update(pair=pair, tf=tf, side=side, year=y, draw=k, n_ev=len(ev_idx))
                                placebo_rows.append(ps)
            print(f"{tf} {pair}: баров {len(df)}, событий N=1 лонг/шорт "
                  f"{int(events(df, 1)[0][valid_path].sum())}/{int(events(df, 1)[1][valid_path].sum())}", flush=True)

    ev = pd.DataFrame(rows); pl = pd.DataFrame(placebo_rows); ab = pd.DataFrame(allbars_rows)
    ev.to_csv(out / "events_pair_year.csv", index=False)
    pl.to_csv(out / "placebo_draws.csv", index=False)
    ab.to_csv(out / "allbars_pair_year.csv", index=False)
    pd.concat(ev_detail).to_csv(out / "events_detail.csv", index=False)

    # ── пул по парам: взвешенно по N событий ─────────────────────────────
    def pooled(df_: pd.DataFrame, keys: List[str]) -> pd.DataFrame:
        g = df_.groupby(keys)
        res = g["N"].sum().to_frame("N")
        for c in METRIC_COLS:
            res[c] = g.apply(lambda x: np.nansum(x[c] * x["N"]) / x["N"].sum())
        return res.reset_index()

    pool_ev = pooled(ev, ["tf", "n", "side", "year"])
    pool_ab = pooled(ab, ["tf", "side", "year"])
    # плацебо пул: по розыгрышу суммируем пары с весом n_ev, затем p50/p95 по розыгрышам
    pl["N"] = pl["n_ev"]
    pool_pl = pooled(pl, ["tf", "side", "year", "draw"])
    q = pool_pl.groupby(["tf", "side", "year"])[["race1_8", "race05_8", "mfe1_8", "net_8", "race1_24", "net_24"]] \
        .quantile([0.5, 0.95]).unstack(level=-1)
    q.columns = [f"{a}_p{int(b * 100)}" for a, b in q.columns]
    q = q.reset_index()
    pool_ev = pool_ev.merge(q, on=["tf", "side", "year"], how="left")
    pool_ev.to_csv(out / "pool_tf_n_side_year.csv", index=False)
    pool_ab.to_csv(out / "pool_allbars.csv", index=False)

    # ── гейт §2 ──────────────────────────────────────────────────────────
    gate: Dict[str, dict] = {}
    for (tf, n_win, side), g in pool_ev.groupby(["tf", "n", "side"]):
        g = g.set_index("year")
        ok_years = [int(y) for y in IS_YEARS if y in g.index and g.loc[y, "race1_8"] > g.loc[y, "race1_8_p95"] and g.loc[y, "net_8"] > 0]
        gate[f"{tf}|N{n_win}|{side}"] = {"years_ok": ok_years, "taken": len(ok_years) >= 3}
    (out / "gate.json").write_text(json.dumps(gate, ensure_ascii=False, indent=1), encoding="utf-8")

    # ── markdown ─────────────────────────────────────────────────────────
    lines: List[str] = ["# BreakoutBar ступень 0 — сводка", "",
                        "Метрики на событие: race1 — доля событий, где +1 ATR коснулось раньше −1 ATR за H баров; race05 — то же со стопом 0.5 ATR; "
                        "mfe1 — доля с MFE ≥ 1 ATR за H; net — средний ход нетто через H в ATR (издержки 0.12 %). "
                        "В скобках — p50 / p95 плацебо (случайные бары того же года и стороны, 200 розыгрышей). «все бары» — контроль дрейфа.", ""]
    for tf in args.tfs:
        for side in ("long", "short"):
            lines += [f"## {tf} · {side}", "",
                      "| N | год | события | race1_8 (p50/p95) | race05_8 (p50/p95) | mfe1_8 (p50/p95) | net_8 (p50/p95) | race1_24 | net_24 (p50/p95) | MFE8 / MAE8 мед. |",
                      "|---|---|---|---|---|---|---|---|---|---|"]
            for n_win in N_AXIS:
                g = pool_ev[(pool_ev.tf == tf) & (pool_ev.side == side) & (pool_ev.n == n_win)].set_index("year")
                for y in ALL_YEARS:
                    if y not in g.index:
                        continue
                    r = g.loc[y]
                    lines.append(
                        f"| {n_win} | {y}{'' if y in IS_YEARS else ' (инф.)'} | {int(r.N)} | "
                        f"{r.race1_8:.3f} ({r.race1_8_p50:.3f}/{r.race1_8_p95:.3f}) | "
                        f"{r.race05_8:.3f} ({r.race05_8_p50:.3f}/{r.race05_8_p95:.3f}) | "
                        f"{r.mfe1_8:.3f} ({r.mfe1_8_p50:.3f}/{r.mfe1_8_p95:.3f}) | "
                        f"{r.net_8:+.3f} ({r.net_8_p50:+.3f}/{r.net_8_p95:+.3f}) | {r.race1_24:.3f} | "
                        f"{r.net_24:+.3f} ({r.net_24_p50:+.3f}/{r.net_24_p95:+.3f}) | {r.mfe_8:.2f} / {r.mae_8:.2f} |")
            a = pool_ab[(pool_ab.tf == tf) & (pool_ab.side == side)].set_index("year")
            for y in ALL_YEARS:
                if y in a.index:
                    r = a.loc[y]
                    lines.append(f"| все бары | {y} | {int(r.N)} | {r.race1_8:.3f} | {r.race05_8:.3f} | {r.mfe1_8:.3f} | {r.net_8:+.3f} | {r.race1_24:.3f} | {r.net_24:+.3f} | {r.mfe_8:.2f} / {r.mae_8:.2f} |")
            lines.append("")
    lines += ["## Гейт §2 (race1_8 > p95 плацебо и net_8 > 0 в ≥ 3 из 4 IS-лет)", "", "| строка | годы ✓ | взято |", "|---|---|---|"]
    for k, v in gate.items():
        lines.append(f"| {k} | {v['years_ok']} | {'✓' if v['taken'] else '✗'} |")
    # пара × год, N = 1, H = 8
    lines += ["", "## Пара × год, N = 1, H = 8: race1_8 · net_8 (плацебо p95 race1 по паре)", ""]
    pl1 = pl.groupby(["tf", "side", "pair", "year"])["race1_8"].quantile(0.95).rename("race1_8_p95").reset_index()
    ev1 = ev[ev.n == 1].merge(pl1, on=["tf", "side", "pair", "year"], how="left")
    for tf in args.tfs:
        for side in ("long", "short"):
            lines += [f"### {tf} · {side}", "", "| пара | " + " | ".join(str(y) for y in ALL_YEARS) + " | лет > p95 (IS) |", "|---|" + "---|" * (len(ALL_YEARS) + 1)]
            for pair in args.pairs:
                g = ev1[(ev1.tf == tf) & (ev1.side == side) & (ev1.pair == pair)].set_index("year")
                cells, ok = [], 0
                for y in ALL_YEARS:
                    if y in g.index:
                        r = g.loc[y]
                        flag = "✓" if (y in IS_YEARS and r.race1_8 > r.race1_8_p95 and r.net_8 > 0) else ""
                        ok += 1 if flag else 0
                        cells.append(f"{int(r.N)} · {r.race1_8:.2f} · {r.net_8:+.2f} {flag}")
                    else:
                        cells.append("—")
                lines.append(f"| {pair} | " + " | ".join(cells) + f" | {ok} |")
            lines.append("")
    # сила пробоя (N = 1, H = 8, пул, IS)
    det = pd.concat(ev_detail)
    det = det[(det.n == 1) & det.year.isin(IS_YEARS)]
    det["bin"] = pd.cut(det["strength"], [-1e9, 0.25, 1.0, 1e9], labels=["< 0.25", "0.25–1", "> 1"])
    lines += ["## Сила пробоя (close − экстремум) / ATR, N = 1, H = 8, пул IS 2022–2025", "",
              "| ТФ | сторона | бин | N | race1_8 | net_8 |", "|---|---|---|---|---|---|"]
    for (tf, side, b), g in det.groupby(["tf", "side", "bin"], observed=True):
        lines.append(f"| {tf} | {side} | {b} | {len(g)} | {g.race1_8.mean():.3f} | {g.net_8.mean():+.3f} |")
    (out / "summary.md").write_text("\n".join(lines), encoding="utf-8")
    print("готово:", out / "summary.md")


if __name__ == "__main__":
    main()
