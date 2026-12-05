"""
Grid-Range: роль в портфеле с трендовыми стратегиями (указание пользователя 12.10). По сделкам узла стенда — месячный P&L; эталон тренда —
200-SMA TSMOM по дневным закрытиям BTC и ETH (лонг при close > SMA200, иначе вне рынка; стейк 100 × плечо 3 на актив, без издержек).
Выход: корреляция месячных P&L, доля месяцев «узел > 0 при TSMOM ≤ 0», P&L узла в трендовые месяцы (|TSMOM| выше медианы) и в нетрендовые,
P&L по кварталам, по режиму BTC (дневной ADX14 терцили).

    bash runs/run_py.sh analytics/runs/grid_range/portfolio_fit.py --trades analytics/runs/grid_range/out/<tag>/trades.feather --node 0 \
        --out analytics/runs/grid_range/out/<tag>/portfolio_fit_<node>.md
"""
from __future__ import annotations

import argparse
import os

import numpy as np
import pandas as pd

DATA = "/home/dev/trade/user-data-ai/data/binance/futures"
NOTIONAL = 300.0


def tsmom_monthly(pair: str) -> pd.Series:
    df = pd.read_feather(f"{DATA}/{pair}_USDT_USDT-2h-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    d = df.set_index("date")["close"].resample("1D").last().dropna()
    sma = d.rolling(200).mean()
    pos = (d > sma).astype(float).shift(1).fillna(0.0)
    ret = d.pct_change().fillna(0.0)
    pnl = NOTIONAL * pos * ret
    return pnl.resample("ME").sum()


def btc_adx_daily() -> pd.Series:
    """Дневной ADX14 BTC (режим рынка) по закрытым дням."""
    df = pd.read_feather(f"{DATA}/BTC_USDT_USDT-2h-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    d = df.set_index("date")[["high", "low", "close"]].resample("1D").agg({"high": "max", "low": "min", "close": "last"}).dropna()
    up, dn = d["high"].diff(), -d["low"].diff()
    plus = pd.Series(np.where((up > dn) & (up > 0), up, 0.0), index=d.index)
    minus = pd.Series(np.where((dn > up) & (dn > 0), dn, 0.0), index=d.index)
    tr = pd.concat([d["high"] - d["low"], (d["high"] - d["close"].shift(1)).abs(), (d["low"] - d["close"].shift(1)).abs()], axis=1).max(axis=1)
    atr = tr.ewm(alpha=1 / 14, adjust=False).mean()
    dip = 100 * plus.ewm(alpha=1 / 14, adjust=False).mean() / atr
    dim = 100 * minus.ewm(alpha=1 / 14, adjust=False).mean() / atr
    dx = 100 * (dip - dim).abs() / (dip + dim).replace(0.0, np.nan)
    return dx.ewm(alpha=1 / 14, adjust=False).mean().shift(1)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--trades", required=True)
    ap.add_argument("--node", type=int, default=0)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    t = pd.read_feather(a.trades)
    t = t[t["node"] == a.node].copy()
    t["open"] = pd.to_datetime(t["open"], utc=True)
    node_m = t.groupby(t["open"].dt.to_period("M"))["pnl"].sum()
    node_m.index = node_m.index.to_timestamp(how="end").tz_localize("UTC").normalize()
    ts = (tsmom_monthly("BTC") + tsmom_monthly("ETH")) / 2.0
    ts.index = ts.index.normalize()
    idx = node_m.index.intersection(ts.index)
    nm, tm = node_m.reindex(idx).fillna(0.0), ts.reindex(idx).fillna(0.0)
    corr = float(np.corrcoef(nm.values, tm.values)[0, 1]) if len(idx) > 3 else np.nan
    trend = tm.abs() > tm.abs().median()
    lines = [f"# Портфельная роль · узел {a.node} · {os.path.basename(os.path.dirname(a.trades))}", "",
             f"Месяцев {len(idx)}; корреляция месячных P&L узла и 200-SMA TSMOM (BTC+ETH, стейк 100 × 3 на актив): **{corr:+.2f}**.",
             f"- месяцев, когда TSMOM ≤ 0: {int((tm <= 0).sum())}, из них узел > 0: {int(((tm <= 0) & (nm > 0)).sum())}; Σ узла в эти месяцы {nm[tm <= 0].sum():+.0f} USDT",
             f"- трендовые месяцы (|TSMOM| выше медианы): Σ узла {nm[trend].sum():+.0f}, среднее {nm[trend].mean():+.0f}/мес; нетрендовые: Σ {nm[~trend].sum():+.0f}, среднее {nm[~trend].mean():+.0f}/мес",
             f"- Σ TSMOM за окно {tm.sum():+.0f} USDT (BTC+ETH ÷ 2), Σ узла {nm.sum():+.0f}; 50/50 портфель: Σ {(nm + tm).sum() / 2:+.0f}, худший месяц {((nm + tm) / 2).min():+.0f} против узла {nm.min():+.0f} и TSMOM {tm.min():+.0f}",
             "", "## По кварталам (Σ узла / Σ TSMOM)", "", "| квартал | узел | TSMOM |", "|---|---:|---:|"]
    q = pd.DataFrame({"node": nm, "ts": tm})
    for p, g in q.groupby(q.index.to_period("Q")):
        lines.append(f"| {p} | {g['node'].sum():+.0f} | {g['ts'].sum():+.0f} |")
    adx = btc_adx_daily()
    t["day"] = t["open"].dt.normalize()
    t["btc_adx"] = adx.reindex(t["day"].values).values
    lines += ["", "## По режиму BTC на входе (дневной ADX14 BTC, терцили сделок)", "", "| терциль ADX BTC | диапазон | N | Σ | PF | WR |", "|---|---|---:|---:|---:|---:|"]
    t["q"] = pd.qcut(t["btc_adx"], 3, labels=False, duplicates="drop")
    for qv, g in t.dropna(subset=["q"]).groupby("q"):
        gp = g["pnl"]
        pf = gp[gp > 0].sum() / max(1e-9, -gp[gp < 0].sum())
        lines.append(f"| {int(qv) + 1} | {g['btc_adx'].min():.0f}–{g['btc_adx'].max():.0f} | {len(g)} | {gp.sum():+.0f} | {pf:.2f} | {100 * (gp > 0).mean():.1f} % |")
    text = "\n".join(lines)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
