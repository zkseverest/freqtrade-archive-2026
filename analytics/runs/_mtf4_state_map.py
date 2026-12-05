#!/usr/bin/env python3
"""
Карта состояний старших ТФ (день, неделя) → исход сделки на 4 конструкциях портфеля
MACross-4h без ML (журнал MACross_SixPairs_Research.md §14, задание пользователя 09.09.2026).

Сделки: опубликованные zip конструкций (ADA+интра, AVAX+tc30, DASH-wa, ATOM+интра),
годы 2022–2025 (IS) + 2026 (информация). Состояние на момент входа — только ЗАКРЫТЫЕ бары
(метод `_mtf_state_map.py`): d_/w_ trend (EMA5−EMA20)/close %, |trend|, aligned (знак ТФ =
направление сделки), d_atr (ATR14%), w_atr (ATR8%); причинные ранги волатильности
d_vol_rank (365 дней), w_vol_rank (104 недели).
Срезы: терцили внутри пары (pooled по рангам), Spearman по парам/годам; согласованность
день / неделя / «И день И неделя» (2×2); волатильность день / неделя / 2D; hindsight-гейты.
Запуск на VPS-2 (пути /root/freqtrade-ai). ⚠ Терцили заднего числа — карта, не симуляция.
"""
from __future__ import annotations

import json
import zipfile
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.stats import spearmanr

ROOT = Path("/root/freqtrade-ai")
DATA = ROOT / "data" / "binance" / "futures"
BR = ROOT / "backtest_results"
YEARS_IS = (2022, 2023, 2024, 2025)
NODES = {
    "ADA+intra": ("ADA", ["2026-09-04_11-48-59", "2026-09-04_11-49-19", "2026-09-04_11-49-40",
                          "2026-09-04_11-50-00", "2026-09-04_11-50-15"]),
    "AVAX+tc30": ("AVAX", ["2026-09-03_03-46-48", "2026-09-03_03-47-07", "2026-09-03_03-47-23",
                           "2026-09-03_03-47-41", "2026-09-03_03-47-56"]),
    "DASH-wa": ("DASH", ["2026-09-03_08-45-34", "2026-09-03_08-45-49", "2026-09-03_08-46-09",
                         "2026-09-03_08-46-26", "2026-09-03_08-46-42"]),
    "ATOM+intra": ("ATOM", ["2026-09-04_11-29-41", "2026-09-04_11-29-54", "2026-09-04_11-30-09",
                            "2026-09-04_11-30-24", "2026-09-04_11-30-35"]),
}
FEATURES = ["w_atr", "w_trend_abs", "d_atr", "d_trend_abs", "d_vol_rank", "w_vol_rank"]


def atr_pct(df: pd.DataFrame, n: int) -> pd.Series:
    tr = pd.concat([df["high"] - df["low"], (df["high"] - df["close"].shift(1)).abs(),
                    (df["low"] - df["close"].shift(1)).abs()], axis=1).max(axis=1)
    return tr.ewm(alpha=1 / n, adjust=False).mean() / df["close"] * 100


def tf_state(df: pd.DataFrame, rule: str, atr_n: int, rank_win: int) -> pd.DataFrame:
    """Состояние ТФ по закрытым барам; avail = момент доступности (закрытие бара)."""
    o = df.set_index("date").resample(rule, label="left", closed="left").agg(
        {"open": "first", "high": "max", "low": "min", "close": "last"}).dropna().reset_index()
    o["avail"] = o["date"] + pd.tseries.frequencies.to_offset(rule)
    e5 = o["close"].ewm(span=5, adjust=False).mean()
    e20 = o["close"].ewm(span=20, adjust=False).mean()
    o["atr"] = atr_pct(o, atr_n)
    o["trend"] = (e5 - e20) / o["close"] * 100
    # причинный ранг волатильности: доля прошлых баров окна с ATR% ниже текущего
    o["vol_rank"] = o["atr"].rolling(rank_win, min_periods=rank_win // 4).apply(
        lambda s: (s[:-1] < s[-1]).mean() if len(s) > 1 else np.nan, raw=True)
    return o[["avail", "atr", "trend", "vol_rank"]]


def load_trades(stems: list[str]) -> pd.DataFrame:
    rows = []
    for y, stem in zip((2022, 2023, 2024, 2025, 2026), stems):
        with zipfile.ZipFile(BR / f"backtest-result-{stem}.zip") as zf:
            s = list(json.loads(zf.read(f"backtest-result-{stem}.json"))["strategy"].values())[0]
        for t in s["trades"]:
            rows.append({"open": pd.Timestamp(t["open_date"]).tz_convert("UTC"),
                         "pnl": t["profit_abs"], "short": bool(t["is_short"]), "year": y})
    return pd.DataFrame(rows)


def build_node(key: str, stems: list[str]) -> pd.DataFrame:
    d4 = pd.read_feather(DATA / f"{key}_USDT_USDT-4h-futures.feather")
    d4["date"] = pd.to_datetime(d4["date"], utc=True)
    tr = load_trades(stems).sort_values("open")
    tr["open"] = tr["open"].astype("datetime64[us, UTC]")
    dirn = np.where(tr["short"], -1.0, 1.0)
    for pref, (rule, n, win) in {"w": ("W-MON", 8, 104), "d": ("1D", 14, 365)}.items():
        st = tf_state(d4, rule, n, win).sort_values("avail")
        st["avail"] = st["avail"].astype("datetime64[us, UTC]")
        m = pd.merge_asof(tr, st, left_on="open", right_on="avail", direction="backward")
        tr[f"{pref}_atr"] = m["atr"].values
        tr[f"{pref}_trend"] = m["trend"].values
        tr[f"{pref}_trend_abs"] = m["trend"].abs().values
        tr[f"{pref}_vol_rank"] = m["vol_rank"].values
        tr[f"{pref}_aligned"] = np.sign(m["trend"].values) == dirn
    return tr.dropna(subset=["w_atr", "d_atr"])


def wr(s: pd.Series) -> float:
    return float((s > 0).mean() * 100) if len(s) else float("nan")


def cell(s: pd.Series) -> str:
    return f"{s.mean():+6.2f}/{wr(s):4.1f}%/{len(s):3d} (Σ{s.sum():+7.1f})" if len(s) else "   —"


def main() -> None:
    pd.set_option("display.width", 240)
    allt = []
    for name, (key, stems) in NODES.items():
        t = build_node(key, stems)
        t["node"] = name
        allt.append(t)
    full = pd.concat(allt, ignore_index=True)
    df = full[full["year"].isin(YEARS_IS)].copy()
    print(f"Сделок IS 2022–25: {len(df)} по 4 конструкциям "
          f"({', '.join(f'{n}={int((df.node==n).sum())}' for n in NODES)}); 2026 отдельно: "
          f"{int((full.year == 2026).sum())}\n")

    # 1) терцили внутри пары
    print("═" * 110)
    print("1) ТЕРЦИЛИ ВНУТРИ ПАРЫ (pooled по рангам): mean PnL / WR% / N по lo-mid-hi; ρ Спирмена; знак по годам")
    for f in FEATURES:
        df["rank"] = df.groupby("node")[f].rank(pct=True)
        df["bin"] = pd.cut(df["rank"], [0, 1 / 3, 2 / 3, 1.0001], labels=["lo", "mid", "hi"])
        g = df.groupby("bin", observed=True)["pnl"]
        r, p = spearmanr(df["rank"], df["pnl"])
        ys = " ".join(f"{y}:{spearmanr(df[df.year == y]['rank'], df[df.year == y]['pnl'])[0]:+.2f}"
                      for y in YEARS_IS)
        cells = " | ".join(f"{b}: {g.get_group(b).mean():+6.2f}/{wr(g.get_group(b)):4.1f}%/{len(g.get_group(b)):3d}"
                           for b in ("lo", "mid", "hi"))
        print(f"{f:12s} {cells}  ρ {r:+.3f} (p={p:.3f})  годы: {ys}")
        per = " ".join(f"{n}:{spearmanr(df[df.node == n]['rank'], df[df.node == n]['pnl'])[0]:+.2f}"
                       for n in NODES)
        print(f"{'':12s} по парам: {per}")

    # 2) согласованность: день / неделя / И день И неделя
    print("\n" + "═" * 110)
    print("2) ПО ТРЕНДУ vs ПРОТИВ: день, неделя, и 2×2 «день × неделя» (mean/WR/N (Σ)); Δmean по годам (по−против)")
    for pref, label in (("d", "день"), ("w", "неделя")):
        col = f"{pref}_aligned"
        yl = " ".join(f"{y}:{df[(df.year == y) & df[col]]['pnl'].mean() - df[(df.year == y) & ~df[col]]['pnl'].mean():+.1f}"
                      for y in YEARS_IS)
        print(f"{label:7s} по тренду {cell(df[df[col]]['pnl'])} · против {cell(df[~df[col]]['pnl'])} · Δ годы: {yl}")
    print("  2×2 pooled:")
    for da in (True, False):
        for wa in (True, False):
            sub = df[(df["d_aligned"] == da) & (df["w_aligned"] == wa)]
            print(f"    день {'по  ' if da else 'прот'} × неделя {'по  ' if wa else 'прот'}: {cell(sub['pnl'])}")
    print("  2×2 по парам (mean/WR/N):")
    for n in NODES:
        s = df[df.node == n]
        row = " | ".join(f"д{'+' if da else '−'}н{'+' if wa else '−'} {cell(s[(s.d_aligned == da) & (s.w_aligned == wa)]['pnl'])}"
                         for da in (True, False) for wa in (True, False))
        print(f"    {n:11s} {row}")

    # 3) волатильность: день / неделя / 2D
    print("\n" + "═" * 110)
    print("3) ВОЛАТИЛЬНОСТЬ: терцили дня × недели (внутри пары, pooled) — mean PnL / WR / N (Σ)")
    df["rv_d"] = df.groupby("node")["d_atr"].rank(pct=True)
    df["rv_w"] = df.groupby("node")["w_atr"].rank(pct=True)
    df["bd"] = pd.cut(df["rv_d"], [0, 1 / 3, 2 / 3, 1.0001], labels=["dLO", "dMID", "dHI"])
    df["bw"] = pd.cut(df["rv_w"], [0, 1 / 3, 2 / 3, 1.0001], labels=["wLO", "wMID", "wHI"])
    for bd in ("dLO", "dMID", "dHI"):
        row = " | ".join(f"{bw}: {cell(df[(df.bd == bd) & (df.bw == bw)]['pnl'])}" for bw in ("wLO", "wMID", "wHI"))
        print(f"    {bd:5s} {row}")
    print("  по парам — знак Спирмена (d_atr, w_atr) и mean PnL в углах dLO×wLO / dHI×wHI:")
    for n in NODES:
        s = df[df.node == n]
        ll = s[(s.bd == "dLO") & (s.bw == "wLO")]["pnl"]
        hh = s[(s.bd == "dHI") & (s.bw == "wHI")]["pnl"]
        print(f"    {n:11s} ρd {spearmanr(s['rv_d'], s['pnl'])[0]:+.2f} ρw {spearmanr(s['rv_w'], s['pnl'])[0]:+.2f} "
              f"| LO×LO {cell(ll)} | HI×HI {cell(hh)}")

    # 4) hindsight-гейты (информационно): что даёт исключение верхних/нижних терцилей
    print("\n" + "═" * 110)
    print("4) HINDSIGHT-ГЕЙТЫ (терцили заднего числа; Σ PnL оставшихся сделок / N / доля лет с +Δ к полному)")
    total = df["pnl"].sum()
    gates = {
        "искл. дня HI": ~(df.bd == "dHI"), "искл. недели HI": ~(df.bw == "wHI"),
        "искл. день HI ИЛИ неделя HI": ~((df.bd == "dHI") | (df.bw == "wHI")),
        "искл. день HI И неделя HI": ~((df.bd == "dHI") & (df.bw == "wHI")),
        "искл. дня LO": ~(df.bd == "dLO"), "искл. недели LO": ~(df.bw == "wLO"),
        "искл. день LO ИЛИ неделя LO": ~((df.bd == "dLO") | (df.bw == "wLO")),
        "только по дневному тренду": df["d_aligned"], "только по недельному": df["w_aligned"],
        "по дню И по неделе": df["d_aligned"] & df["w_aligned"],
        "по дню ИЛИ по неделе": df["d_aligned"] | df["w_aligned"],
        "против недели": ~df["w_aligned"], "против недели, по дню": df["d_aligned"] & ~df["w_aligned"],
    }
    for name, mask in gates.items():
        kept = df[mask]
        removed = df[~mask]
        yrs = sum(1 for y in YEARS_IS if kept[kept.year == y]["pnl"].sum() > df[df.year == y]["pnl"].sum())
        print(f"    {name:32s} Σ {kept['pnl'].sum():+8.1f} (полный {total:+8.1f}, Δ {kept['pnl'].sum() - total:+7.1f}) "
              f"N {len(kept):4d}/{len(df)} · срезано PnL {removed['pnl'].sum():+7.1f} · лет с +Δ {yrs}/4")

    # 5) 2026 отдельно (информация): согласованность и вола
    print("\n" + "═" * 110)
    print("5) 2026 (инфо, все 4 пары): по/против дня и недели; терцили дня/недели по IS-границам пары")
    f26 = full[full.year == 2026].copy()
    for pref, label in (("d", "день"), ("w", "неделя")):
        col = f"{pref}_aligned"
        print(f"    {label:7s} по {cell(f26[f26[col]]['pnl'])} · против {cell(f26[~f26[col]]['pnl'])}")
    print(f"    по дню И по неделе {cell(f26[f26.d_aligned & f26.w_aligned]['pnl'])} · "
          f"против недели И по дню {cell(f26[f26.d_aligned & ~f26.w_aligned]['pnl'])}")
    print("    причинные ранги волы (среднее по сделкам 2026): "
          f"день {f26['d_vol_rank'].mean():.2f} (IS {df['d_vol_rank'].mean():.2f}), "
          f"неделя {f26['w_vol_rank'].mean():.2f} (IS {df['w_vol_rank'].mean():.2f})")


if __name__ == "__main__":
    main()
