"""Сверка live bot1 ↔ бэктесты 2026-09-17 (варианты данных full/live × периоды p1/p2).
Агрегаты, коридор #33, matched-сделки (пара+направление, вход ±2ч), таблица пара × вариант × период."""
from __future__ import annotations

import glob
import json
import zipfile

import numpy as np
import pandas as pd

W = "/w"
P1 = (pd.Timestamp("2026-06-23", tz="UTC"), pd.Timestamp("2026-08-24", tz="UTC"))
P2 = (pd.Timestamp("2026-08-24", tz="UTC"), pd.Timestamp("2026-09-14", tz="UTC"))
BLIND = [("2026-08-26 16:00", "2026-08-28 07:00"), ("2026-08-29 16:00", "2026-08-31 09:00"),
         ("2026-08-31 11:00", "2026-09-01 11:00")]
pd.set_option("display.width", 260)
pd.set_option("display.max_rows", 400)


def load_bt(var: str, per: str) -> pd.DataFrame:
    """Сделки из zip бэктеста."""
    z = sorted(glob.glob(f"{W}/results/{var}_{per}/backtest-result-*.zip"))[-1]
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        js = json.loads(zf.read(name))
    st = js["strategy"]["PPRFreqAI_TC_F0nf"]
    t = pd.DataFrame(st["trades"])
    t["open_date"] = pd.to_datetime(t["open_date"], utc=True)
    t["close_date"] = pd.to_datetime(t["close_date"], utc=True)
    t = t.rename(columns={"profit_abs": "close_profit_abs"})
    t["is_short"] = t["is_short"].astype(int)
    return t


def agg(df: pd.DataFrame) -> pd.Series:
    p = df["close_profit_abs"]
    gl = -p[p < 0].sum()
    return pd.Series({"N": len(df), "PnL": round(p.sum(), 2),
                      "WR%": round(100 * (p > 0).mean(), 1) if len(df) else np.nan,
                      "PF": round(p[p > 0].sum() / gl, 2) if gl > 0 else np.nan,
                      "L": int((df.is_short == 0).sum()), "S": int((df.is_short == 1).sum()),
                      "PnL_L": round(p[df.is_short == 0].sum(), 2), "PnL_S": round(p[df.is_short == 1].sum(), 2)})


def in_blind(ts: pd.Series) -> pd.Series:
    m = pd.Series(False, index=ts.index)
    for a, b in BLIND:
        m |= (ts >= pd.Timestamp(a, tz="UTC")) & (ts < pd.Timestamp(b, tz="UTC"))
    return m


def match(live: pd.DataFrame, bt: pd.DataFrame, tol_h: float = 2.0) -> pd.DataFrame:
    """Жадное сопоставление: пара+направление, |Δвход| ≤ tol_h."""
    used: set[int] = set()
    out = []
    for i, r in live.iterrows():
        c = bt[(bt.pair == r.pair) & (bt.is_short == r.is_short)]
        c = c[~c.index.isin(used)]
        if c.empty:
            continue
        dt = (c.open_date - r.open_date).abs().dt.total_seconds() / 3600
        j = dt.idxmin()
        if dt[j] <= tol_h:
            used.add(j)
            out.append({"pair": r.pair, "short": r.is_short, "live_open": r.open_date,
                        "live_pnl": r.close_profit_abs, "bt_pnl": bt.loc[j, "close_profit_abs"],
                        "live_exit": r.exit_reason, "bt_exit": bt.loc[j, "exit_reason"]})
    return pd.DataFrame(out)


live = pd.read_csv(f"{W}/analysis/bot1_trades.csv")
live["open_date"] = pd.to_datetime(live["open_date"], utc=True, format="mixed")
live["close_date"] = pd.to_datetime(live["close_date"], utc=True, format="mixed")
live = live[live.is_open == 0]

bts = {(v, p): load_bt(v, p) for v in ("full", "live") for p in ("p1", "p2")}
rows = {}
pair_tab = []
for per, (a, b) in (("p1", P1), ("p2", P2)):
    L = live[(live.open_date >= a) & (live.open_date < b)]
    rows[(per, "LIVE")] = agg(L)
    pair_tab.append(L.groupby("pair")["close_profit_abs"].agg(["count", "sum"]).add_prefix(f"{per}_LIVE_"))
    for var in ("full", "live"):
        B = bts[(var, per)]
        B = B[(B.open_date >= a) & (B.open_date < b)]
        tag = "BT_полные_данные" if var == "full" else "BT_как_у_бота(BTC/SOL заморожены)"
        rows[(per, tag)] = agg(B)
        if per == "p2":
            rows[(per, tag + " без слепых окон")] = agg(B[~in_blind(B.open_date)])
        pair_tab.append(B.groupby("pair")["close_profit_abs"].agg(["count", "sum"]).add_prefix(f"{per}_{var}_"))
        m = match(L, B)
        n_m = len(m)
        med = (m.live_pnl - m.bt_pnl).abs().median() if n_m else np.nan
        rows[(per, tag)]["matched"] = f"{n_m}/{len(L)} ({100 * n_m / max(len(L), 1):.0f}%)"
        rows[(per, tag)]["med|ΔPnL|matched"] = round(med, 2) if n_m else np.nan
        rows[(per, tag)]["exit_mix"] = B.exit_reason.value_counts().to_dict()
    rows[(per, "LIVE")]["exit_mix"] = L.exit_reason.value_counts().to_dict()

S = pd.DataFrame(rows).T
print("=== СВОДКА live vs bt ===")
print(S.to_string())

print("\n=== КОРРИДОР #33 (N ±25%, WR ±7пп, PF ±0.25) ===")
for per in ("p1", "p2"):
    Lr = S.loc[(per, "LIVE")]
    for tag in [i[1] for i in S.index if i[0] == per and i[1] != "LIVE"]:
        Br = S.loc[(per, tag)]
        dN = 100 * (Lr.N / Br.N - 1) if Br.N else np.nan
        dWR = Lr["WR%"] - Br["WR%"]
        dPF = Lr.PF - Br.PF
        ok = abs(dN) <= 25 and abs(dWR) <= 7 and abs(dPF) <= 0.25
        print(f"{per} {tag:48s} ΔN {dN:+6.1f}%  ΔWR {dWR:+5.1f}пп  ΔPF {dPF:+5.2f}  → {'ВНУТРИ' if ok else 'ВНЕ'}")

print("\n=== ПАРА × ВАРИАНТ × ПЕРИОД (N / PnL USDT) ===")
T = pd.concat(pair_tab, axis=1).fillna(0)
for per in ("p1", "p2"):
    cols = [c for c in T.columns if c.startswith(per)]
    X = T[cols].copy()
    X.columns = [c.replace(f"{per}_", "") for c in X.columns]
    X["Δ(live−full)"] = X["LIVE_sum"] - X["full_sum"]
    X["Δ(live−livelike)"] = X["LIVE_sum"] - X["live_sum"]
    X = X.sort_values("LIVE_sum")
    tot = X.sum().to_frame("Σ").T
    print(f"\n--- {per} ---")
    print(pd.concat([X, tot]).round(2).to_string())

# влияние заморозки BTC/SOL: full vs live-like по сделкам
print("\n=== full vs live-like: совпадение сделок между двумя бэктестами ===")
for per in ("p1", "p2"):
    F, Lk = bts[("full", per)], bts[("live", per)]
    m = match(Lk, F, tol_h=0.5)
    print(f"{per}: full N={len(F)}, live-like N={len(Lk)}, совпало {len(m)} ({100 * len(m) / max(len(Lk), 1):.0f}% от live-like)")
