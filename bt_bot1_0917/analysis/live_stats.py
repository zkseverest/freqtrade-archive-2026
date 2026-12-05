"""Разбор живых сделок bot1 (2026-09-17): агрегаты, пары, направления, выходы, недели,
проверка структурного стопа/тейка по OHLCV, серии, перезаходы после SL."""
from __future__ import annotations

import sys

import numpy as np
import pandas as pd

A = "/w/analysis"
D = "/w/data_live/binance/futures"
WALLET = 5000.0
CUT = pd.Timestamp("2026-08-24 12:45", tz="UTC")  # смена каденции 24ч → 72ч

pd.set_option("display.width", 250)
pd.set_option("display.max_rows", 200)
pd.set_option("display.max_columns", 30)


def agg(df: pd.DataFrame) -> pd.Series:
    """Сводные метрики набора сделок."""
    p = df["close_profit_abs"]
    gw, gl = p[p > 0].sum(), -p[p < 0].sum()
    return pd.Series({
        "N": len(df),
        "PnL": round(p.sum(), 2),
        "WR%": round(100 * (p > 0).mean(), 1) if len(df) else np.nan,
        "PF": round(gw / gl, 2) if gl > 0 else np.inf,
        "avg_win": round(p[p > 0].mean(), 2) if (p > 0).any() else np.nan,
        "avg_loss": round(p[p < 0].mean(), 2) if (p < 0).any() else np.nan,
        "L": int(df["is_short"].eq(0).sum()),
        "S": int(df["is_short"].eq(1).sum()),
    })


def max_dd(p: pd.Series) -> tuple[float, float]:
    """Макс. просадка от стартового баланса (эквити начинается с кошелька)."""
    eq = pd.concat([pd.Series([WALLET]), WALLET + p.cumsum()], ignore_index=True)
    dd = eq.cummax() - eq
    i = dd.idxmax()
    return round(dd.max(), 2), round(100 * dd.max() / eq.cummax()[i], 2)


def streak(p: pd.Series) -> int:
    """Максимальная серия убыточных сделок подряд."""
    best = cur = 0
    for v in p:
        cur = cur + 1 if v < 0 else 0
        best = max(best, cur)
    return best


t = pd.read_csv(f"{A}/bot1_trades.csv")
for c in ("open_date", "close_date"):
    t[c] = pd.to_datetime(t[c], utc=True, format="mixed")
t = t[t["is_open"] == 0].sort_values("close_date").reset_index(drop=True)
t["dur_h"] = (t["close_date"] - t["open_date"]).dt.total_seconds() / 3600
t["dir"] = np.where(t["is_short"] == 1, "short", "long")

print("=== ИТОГ ===")
print(agg(t).to_string())
dd_abs, dd_pct = max_dd(t["close_profit_abs"])
print(f"maxDD {dd_abs} USDT / {dd_pct}%  | max loss streak {streak(t['close_profit_abs'])}")
print(f"first open {t.open_date.min()}  last close {t.close_date.max()}")
print(f"fees≈{(t.fee_open * t.stake_amount * t.leverage + t.fee_close * t.stake_amount * t.leverage).sum():.2f}  funding_fees={t.funding_fees.sum():.2f}")

print("\n=== ДО / ПОСЛЕ 24.08 12:45 (каденция 24ч / 72ч) ===")
print(pd.DataFrame({"до 24.08": agg(t[t.open_date < CUT]), "после 24.08": agg(t[t.open_date >= CUT])}).T.to_string())

print("\n=== ПО НАПРАВЛЕНИЮ ===")
print(t.groupby("dir").apply(agg).to_string())

print("\n=== ПО ПАРАМ (сорт. по PnL) ===")
pp = t.groupby("pair").apply(agg).sort_values("PnL", ascending=False)
pl = t[t.dir == "long"].groupby("pair")["close_profit_abs"].sum().rename("PnL_L")
ps = t[t.dir == "short"].groupby("pair")["close_profit_abs"].sum().rename("PnL_S")
pp = pp.join(pl).join(ps).fillna({"PnL_L": 0, "PnL_S": 0})
pb = t[t.open_date < CUT].groupby("pair")["close_profit_abs"].agg(["count", "sum"]).rename(columns={"count": "N_до", "sum": "PnL_до"})
pa = t[t.open_date >= CUT].groupby("pair")["close_profit_abs"].agg(["count", "sum"]).rename(columns={"count": "N_после", "sum": "PnL_после"})
pp = pp.join(pb).join(pa).fillna(0).round(2)
print(pp.to_string())
pp.to_csv(f"{A}/live_by_pair.csv")

print("\n=== ПО ПРИЧИНЕ ВЫХОДА ===")
print(t.groupby("exit_reason").apply(agg).to_string())
print(t.groupby(["exit_reason"])["dur_h"].describe().round(1).to_string())

print("\n=== ПО МЕСЯЦАМ (по закрытию) ===")
print(t.groupby(t.close_date.dt.strftime("%Y-%m")).apply(agg).to_string())

print("\n=== ПО НЕДЕЛЯМ (по открытию) ===")
wk = t.groupby(t.open_date.dt.tz_localize(None).dt.to_period("W-SUN").dt.start_time).apply(agg)
wk["cum"] = wk["PnL"].cumsum().round(2)
print(wk.to_string())

# ── перезаходы после SL: та же пара+направление, вход ≤24ч после SL-выхода ──
print("\n=== ПЕРЕЗАХОДЫ ≤24ч ПОСЛЕ SL (та же пара и направление) ===")
rows = []
for _, g in t.sort_values("open_date").groupby(["pair", "dir"]):
    g = g.reset_index(drop=True)
    for i in range(1, len(g)):
        prev = g.iloc[i - 1]
        if prev["exit_reason"] in ("stop_loss", "stoploss_on_exchange", "trailing_stop_loss") and \
                0 <= (g.iloc[i]["open_date"] - prev["close_date"]).total_seconds() <= 86400:
            rows.append(g.iloc[i])
re = pd.DataFrame(rows)
if len(re):
    print(agg(re).to_string())

# ── проверка структурного стопа/тейка по OHLCV ──
print("\n=== ПРОВЕРКА СТОП/ТЕЙК vs ОЖИДАЕМОЕ ПО СВЕЧАМ ===")
ohlcv: dict[str, pd.DataFrame] = {}
chk = []
for _, r in t.iterrows():
    sym = r["pair"].replace("/", "_").replace(":", "_")
    if sym not in ohlcv:
        d = pd.read_feather(f"{D}/{sym}-1h-futures.feather")
        d["date"] = pd.to_datetime(d["date"], utc=True)
        ohlcv[sym] = d.set_index("date")
    d = ohlcv[sym]
    sig = r["open_date"].floor("h") - pd.Timedelta(hours=1)  # сигнальная (закрытая) свеча
    if sig not in d.index:
        continue
    i = d.index.get_loc(sig)
    c2, prev = d.iloc[i], d.iloc[i - 1]
    entry = c2["close"]
    if r["dir"] == "long":
        sl = prev["low"] * 0.999
        risk = entry - sl
        tp = entry + 2 * risk
    else:
        sl = prev["high"] * 1.001
        risk = sl - entry
        tp = entry - 2 * risk
    chk.append({
        "id": r["id"], "pair": r["pair"], "dir": r["dir"], "exit": r["exit_reason"],
        "open_rate": r["open_rate"], "entry_exp": entry,
        "entry_dev%": 100 * (r["open_rate"] / entry - 1),
        "sl_db": r["stop_loss"], "isl_db": r["initial_stop_loss"], "sl_exp": sl,
        "sl_dev%": 100 * (r["stop_loss"] / sl - 1),
        "isl_dev%": 100 * (r["initial_stop_loss"] / sl - 1),
        "risk%": 100 * risk / entry, "tp_exp": tp, "close_rate": r["close_rate"],
        "tp_slip%": 100 * ((r["close_rate"] / tp - 1) if r["dir"] == "long" else (tp / r["close_rate"] - 1)),
        "sig_ppr": bool(
            (prev["close"] < prev["open"]) and (prev["low"] < d.iloc[i - 2]["low"]) and (c2["close"] > c2["open"])
            and (c2["close"] > prev["high"]) and (c2["low"] >= prev["low"])
        ) if r["dir"] == "long" else bool(
            (prev["close"] > prev["open"]) and (prev["high"] > d.iloc[i - 2]["high"]) and (c2["close"] < c2["open"])
            and (c2["close"] < prev["low"]) and (c2["high"] <= prev["high"])
        ),
        "dur_h": r["dur_h"], "pnl": r["close_profit_abs"],
    })
ck = pd.DataFrame(chk)
ck.to_csv(f"{A}/live_sltp_check.csv", index=False)
print(f"проверено {len(ck)} из {len(t)}; PPR на сигнальной свече подтверждён: {ck.sig_ppr.sum()}")
print("отклонение цены входа, %:", ck["entry_dev%"].describe().round(3).to_dict())
print("отклонение финального стопа от структурного, %:", ck["sl_dev%"].describe().round(3).to_dict())
print("отклонение initial_stop_loss от структурного, %:", ck["isl_dev%"].describe().round(3).to_dict())
bad = ck[ck["sl_dev%"].abs() > 0.05]
print(f"сделок со стопом ≠ структурному (>0.05%): {len(bad)}")
if len(bad):
    print(bad[["id", "pair", "dir", "exit", "open_rate", "sl_db", "sl_exp", "sl_dev%", "risk%", "pnl"]].round(4).to_string())
print("риск (дистанция стопа), % цены:", ck["risk%"].describe().round(2).to_dict())
tpx = ck[ck.exit.str.startswith("tp")]
print("проскальзывание тейка (close vs tp), %:", tpx["tp_slip%"].describe().round(3).to_dict())
slx = ck[ck.exit.str.contains("stop")]
slx = slx.assign(sl_slip=100 * np.where(slx.dir == "long", slx.close_rate / slx.sl_db - 1, slx.sl_db / slx.close_rate - 1))
print("проскальзывание стопа (close vs stop_loss), %:", slx["sl_slip"].describe().round(3).to_dict())
te = ck[ck.exit == "time_exit"]
print("time_exit длительность:", te["dur_h"].describe().round(1).to_dict())
sys.stdout.flush()
