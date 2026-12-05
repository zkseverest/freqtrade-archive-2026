"""
Grid-Range: наглядная иллюстрация финалиста G («Боллинджер-в-балансе-50 с решёткой») на реальных сделках стенда.

Локальный лёгкий расчёт одной пары (индикаторы ядра + симуляция стенда с трассировкой событий), картинка — в проект рядом с журналом.
    python3 analytics/runs/grid_range/illustrate_g.py --pair ZEC --years 2024-2025 --out user-data-ai/strategies/Grid_Range_G_illustration.png
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict, List, Optional, Tuple

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics/runs/grid_range")
import grid_stand as gs  # noqa: E402
from analytics.signals import grid_range as gc  # noqa: E402

import matplotlib  # noqa: E402

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import Patch  # noqa: E402
from matplotlib.lines import Line2D  # noqa: E402


def trades_with_trace(ctx: Dict, nd: Dict) -> List[Dict]:
    """Все сделки узла на паре (как run_node_pair), каждая — со списком событий trace."""
    ind_df = gs.indicators_for(ctx, nd)
    idx, side = gs.signals_for(ctx, nd, ind_df)
    cols = ("atr14", "g_hi", "g_lo", "g_mean", "cs_dn", "cs_up", "g_quiet", "adx14", "g_ema3", "g_vah", "g_val", "g_poc")
    ind = {c: ind_df[c].values for c in cols}
    ind["_df"] = ind_df
    ind["_low"] = ctx["tfdf"]["low"].rolling(2, min_periods=1).min().values.astype(float)
    ind["_high"] = ctx["tfdf"]["high"].rolling(2, min_periods=1).max().values.astype(float)
    ind["_volr"] = ind_df["vol_ratio20"].values.astype(float)
    bpt = 2
    out: List[Dict] = []
    last_exit_bar = -1
    for t in range(len(idx)):
        i = int(idx[t])
        if i <= last_exit_bar:
            continue
        trace: List = []
        tr = gs.simulate(ctx, nd, ind, i, int(side[t]), trace=trace)
        if tr is None:
            continue
        last_exit_bar = tr["jx"] // bpt
        tr["trace"] = trace
        tr["open"] = ctx["dates"][i + 1]
        out.append(tr)
    return out, ind_df


def setup_bar(ind_df: pd.DataFrame, tfdf: pd.DataFrame, nd: Dict, i: int, side: int) -> Optional[int]:
    """Бар сетапа (возврат закрытия внутрь ленты) в окне confirm_win до сигнального бара i (на i закрылся пин-бар)."""
    close = tfdf["close"]
    if side == 1:
        m = (close.shift(1) < ind_df["g_bb_lo"].shift(1)) & (close > ind_df["g_bb_lo"])
    else:
        m = (close.shift(1) > ind_df["g_bb_up"].shift(1)) & (close < ind_df["g_bb_up"])
    w = int(nd["confirm_win"])
    for k in range(i, i - w - 1, -1):
        if k >= 0 and bool(m.iloc[k]):
            return k
    return None


def draw_candles(ax, dates: pd.DatetimeIndex, o: np.ndarray, h: np.ndarray, l: np.ndarray, c: np.ndarray, width: float) -> None:
    up = c >= o
    ax.vlines(dates, l, h, color=np.where(up, "#2e7d32", "#c62828"), linewidth=0.8, zorder=2)
    ax.bar(dates, np.abs(c - o), bottom=np.minimum(o, c), width=width, color=np.where(up, "#66bb6a", "#ef5350"),
           edgecolor=np.where(up, "#2e7d32", "#c62828"), linewidth=0.6, zorder=3)


def plot_trade(ax, ctx: Dict, ind_df: pd.DataFrame, nd: Dict, tr: Dict, title: str) -> None:
    tfdf = ctx["tfdf"]
    dates = ctx["dates"]
    i = tr["i"]
    side = tr["side"]
    jx_bar = tr["jx"] // 2
    a0, a1 = max(0, i - 26), min(len(dates) - 1, jx_bar + 8)
    sl = slice(a0, a1 + 1)
    d = dates[sl]
    o, h, l, c = (tfdf[k].values[sl].astype(float) for k in ("open", "high", "low", "close"))
    width = pd.Timedelta(hours=2) * 0.7
    # область стоимости 50 баров (VAL–VAH) — плавает по барам; SMA20; лента 20 / 2σ
    val, vah, poc = ind_df["g_val"].values[sl], ind_df["g_vah"].values[sl], ind_df["g_poc"].values[sl]
    ax.fill_between(d, val, vah, color="#b39ddb", alpha=0.25, zorder=1, label="область стоимости (70 % объёма 50 баров)")
    ax.plot(d, poc, color="#7e57c2", linewidth=0.8, linestyle=":", zorder=2, label="POC (пик объёма)")
    ax.plot(d, ind_df["g_bb_up"].values[sl], color="#90a4ae", linewidth=0.9, zorder=2)
    ax.plot(d, ind_df["g_bb_lo"].values[sl], color="#90a4ae", linewidth=0.9, zorder=2, label="лента Боллинджера 20 / 2σ")
    ax.plot(d, ind_df["sma20"].values[sl], color="#ff8f00", linewidth=1.6, zorder=4, label="SMA20 (цель выхода)")
    draw_candles(ax, d, o, h, l, c, width)
    # сетап, пин-бар, вход
    k_setup = setup_bar(ind_df, tfdf, nd, i, side)
    if k_setup is not None:
        ax.annotate("① сетап: закрытие\nвернулось в ленту", xy=(dates[k_setup], c[k_setup - a0]), xytext=(-85, -40 if side == 1 else 40),
                    textcoords="offset points", fontsize=8.5, ha="center", arrowprops=dict(arrowstyle="->", color="#37474f"), color="#37474f")
    ax.annotate("② пин-бар\n(подтверждение)", xy=(dates[i], l[i - a0] if side == 1 else h[i - a0]), xytext=(10, -46 if side == 1 else 46),
                textcoords="offset points", fontsize=8.5, ha="center", arrowprops=dict(arrowstyle="->", color="#37474f"), color="#37474f")
    p0 = tr["p0"]
    t_entry = dates[i + 1]
    t_exit = dates[min(jx_bar, len(dates) - 1)]
    ax.scatter([t_entry], [p0], marker="^" if side == 1 else "v", s=120, color="#1b5e20", zorder=6, label="③ вход 1 (open следующего бара)")
    # уровни решётки от первого входа и фактические докупки
    u = p0 / 100.0
    levels = [p0 - side * float(nd["step"]) * k * u for k in range(1, int(nd["max_adds"]) + 1)]
    for k, lv in enumerate(levels, 1):
        ax.hlines(lv, t_entry, t_exit, color="#1565c0", linestyle=(0, (4, 3)), linewidth=0.9, zorder=3,
                  label=f"уровни докупок: вход ∓ {float(nd['step']):.2f} % × 1, 2, 3" if k == 1 else None)
    adds = [e for e in tr["trace"] if e[0] == "add"]
    for n_, (_, j, px, lv) in enumerate(adds, 2):
        tj = ctx["dates"][j // 2] + pd.Timedelta(hours=j % 2)
        ax.scatter([tj], [px], marker="^" if side == 1 else "v", s=85, color="#1565c0", zorder=6, label="④ докупка (open 1h-свечи у уровня)" if n_ == 2 else None)
        dy = (-14 if n_ % 2 == 0 else -25) if side == 1 else (10 if n_ % 2 == 0 else 21)
        ax.annotate(f"нога {n_}", xy=(tj, px), xytext=(0, dy), textcoords="offset points", fontsize=7.5, ha="center", color="#1565c0")
    # стоп
    ax.hlines(tr["stop"], t_entry, t_exit, color="#b71c1c", linestyle="--", linewidth=1.3, zorder=3,
              label=f"общий стоп: вход ∓ {float(nd['sl']):.1f} × ATR14 (заморожен на сделку)")
    ax.text(t_exit, tr["stop"], f" стоп {tr['stop']:.4g} ", fontsize=7.5, color="#b71c1c", va="bottom" if side == 1 else "top", ha="right")
    # выход
    ex = tr["exit_px"]
    reason = {"mean": "⑤ выход всей позиции: закрытие 2h за SMA20 → по open", "stop": "⑤ стоп: вся позиция внутри 1h-свечи",
              "time": "⑤ барьер 96 ч"}.get(tr["reason"], tr["reason"])
    ax.scatter([t_exit], [ex], marker="x", s=130, color="#b71c1c" if tr["reason"] == "stop" else "#ff6f00", linewidths=2.4, zorder=7, label=reason)
    n_legs = 1 + len(adds)
    rus = {"mean": "закрытие за SMA20", "stop": "стоп", "time": "барьер 96 ч"}.get(tr["reason"], tr["reason"])
    ax.set_title(f"{title}: {ctx['pair']}/USDT {'лонг' if side == 1 else 'шорт'} · вход {t_entry:%Y-%m-%d %H:%M} UTC · ног {n_legs} · "
                 f"выход «{rus}» {t_exit:%m-%d %H:%M} · P&L {tr['pnl']:+.1f} USDT (стейк 100 × 3 на ногу, с издержками)", fontsize=10, loc="left")
    ax.grid(alpha=0.25)
    ax.set_xlim(d[0] - pd.Timedelta(hours=2), d[-1] + pd.Timedelta(hours=2))
    ymin, ymax = min(l.min(), tr["stop"], min(levels)), max(h.max(), max(levels))
    pad = (ymax - ymin) * 0.08
    ax.set_ylim(ymin - pad, ymax + pad)
    ax.tick_params(labelsize=8)


def plot_state(ax, ctx: Dict, ind_df: pd.DataFrame, nd: Dict, tr: Dict) -> None:
    """Нижняя панель: ранг ATR % (фильтр ≥ vol_min) и флаг «цена внутри области стоимости»."""
    dates = ctx["dates"]
    i = tr["i"]
    jx_bar = tr["jx"] // 2
    a0, a1 = max(0, i - 26), min(len(dates) - 1, jx_bar + 8)
    sl = slice(a0, a1 + 1)
    d = dates[sl]
    vr = ind_df["vol_rank_365"].values[sl]
    ax.plot(d, vr, color="#6d4c41", linewidth=1.2, label="ранг ATR % за 365 дней")
    ax.axhline(float(nd["vol_min"]), color="#6d4c41", linestyle=":", linewidth=1, label=f"порог ранга ≥ {float(nd['vol_min']):.2f}")
    inva = ind_df["in_va"].values[sl].astype(bool)
    ax.fill_between(d, 0, 1, where=inva, color="#b39ddb", alpha=0.3, step="mid", label="закрытие внутри области стоимости")
    ax.axvline(dates[i], color="#37474f", linewidth=0.8, linestyle="--")
    ax.set_ylim(0, 1.02)
    ax.set_xlim(d[0] - pd.Timedelta(hours=2), d[-1] + pd.Timedelta(hours=2))
    ax.grid(alpha=0.25)
    ax.tick_params(labelsize=8)
    ax.legend(fontsize=7.5, loc="lower left", ncol=3, framealpha=0.9)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pair", default="ZEC")
    ap.add_argument("--years", default="2024-2025")
    ap.add_argument("--node", default="/home/dev/trade/analytics/runs/grid_range/grid_finalist.json")
    ap.add_argument("--out", default="/home/dev/trade/user-data-ai/strategies/Grid_Range_G_illustration.png")
    ap.add_argument("--pick", default="", help="индексы сигнальных баров двух сделок через запятую (по умолчанию — автоматический выбор)")
    a = ap.parse_args()
    y0, y1 = (int(x) for x in a.years.split("-"))
    nd = gs.norm_node(json.load(open(a.node)))
    ctx = gs.build_ctx(a.pair, "2h", list(range(y0, y1 + 1)))
    trades, ind_df = trades_with_trace(ctx, nd)
    df = pd.DataFrame([{k: v for k, v in t.items() if k != "trace"} for t in trades])
    print(f"{a.pair} {a.years}: сделок {len(df)}, Σ {df['pnl'].sum():+.0f}, причины {df['reason'].value_counts().to_dict()}, ног {df['max_legs'].mean():.2f}")
    if a.pick:
        picks = [int(x) for x in a.pick.split(",")]
        chosen = [t for p in picks for t in trades if t["i"] == p]
    else:
        # А — лонг с ≥ 2 докупками, выход по SMA20, не короче 8 баров (типичный выигрыш решётки, верхняя четверть по P&L);
        # Б — полная решётка (3 докупки), дошедшая до стопа (медианный проигрыш)
        cand_a = [t for t in trades if t["side"] == 1 and t["reason"] == "mean" and t["n_adds"] >= 2 and t["dur_h"] >= 16]
        cand_b = [t for t in trades if t["reason"] == "stop" and t["n_adds"] >= 3]
        cand_a.sort(key=lambda t: -t["pnl"])
        cand_b.sort(key=lambda t: t["pnl"])
        chosen = [cand_a[len(cand_a) // 4] if cand_a else trades[0], cand_b[len(cand_b) // 2] if cand_b else trades[-1]]
    fig = plt.figure(figsize=(17, 13.5))
    gsp = fig.add_gridspec(5, 1, height_ratios=[4, 1.1, 4, 1.1, 1.6], hspace=0.38)
    titles = ["А. Выигрыш решётки", "Б. Проигрыш решётки"]
    for r, tr in enumerate(chosen[:2]):
        ax = fig.add_subplot(gsp[2 * r])
        plot_trade(ax, ctx, ind_df, nd, tr, titles[r])
        if r == 0:
            ax.legend(fontsize=7.8, loc="upper left", ncol=3, framealpha=0.92)
        ax2 = fig.add_subplot(gsp[2 * r + 1], sharex=ax)
        plot_state(ax2, ctx, ind_df, nd, tr)
    axt = fig.add_subplot(gsp[4])
    axt.axis("off")
    rules = (
        "ФИНАЛИСТ G — правила (2h, 36 пар, обе стороны; лонг описан, шорт зеркально):\n"
        "ВХОД (сигнальный бар = закрытый бар 2h, исполнение рынком по open следующего бара):  (1) сетап — закрытие вернулось внутрь нижней ленты Боллинджера 20/2σ (прошлое закрытие было ниже ленты, текущее выше);  "
        "(2) состояние — закрытие внутри области стоимости (70 % объёма предыдущих 50 баров, корзины 0.5 ATR) и ранг ATR %/цена за 365 дней ≥ 0.5;\n"
        "        (3) подтверждение — на баре сетапа или в следующих 2 барах закрылся пин-бар (нижняя тень ≥ 2× тела и ≥ 2× верхней тени, тело ≥ 5 % диапазона), закрытие всё ещё ниже SMA20 и внутри ленты.\n"
        "РЕШЁТКА: 3 докупки по 100 USDT × 3 на уровнях вход − 0.75 % / 1.5 % / 2.25 % (по open 1h-свечи, не более одной на бар 2h, без условий); ноги держатся до общего выхода (тейков по ногам нет).\n"
        "ВЫХОД (вся позиция, все ноги разом): закрытие бара 2h ≥ текущей SMA20 → по open следующей свечи; барьер 96 ч; СТОП (общий, заморожен): цена первого входа − 3.5 × ATR14 сигнального бара, внутри 1h-свечи."
    )
    axt.text(0.0, 1.0, rules, fontsize=8.6, va="top", ha="left", family="DejaVu Sans", wrap=True,
             bbox=dict(boxstyle="round,pad=0.5", facecolor="#fffde7", edgecolor="#bdbdbd"))
    fig.suptitle(f"Grid-Range финалист G — как работает (стенд, {a.pair}/USDT, {a.years}; издержки 0.06 % × 2 + проскальзывание 0.02 % × 2 + фандинг)", fontsize=12.5, y=0.995)
    os.makedirs(os.path.dirname(a.out), exist_ok=True)
    fig.savefig(a.out, dpi=120, bbox_inches="tight")
    print("→", a.out, "| сделки:", [(t["i"], str(t["open"])[:16], t["side"], t["reason"], t["n_adds"], round(t["pnl"], 1)) for t in chosen[:2]])


if __name__ == "__main__":
    main()
