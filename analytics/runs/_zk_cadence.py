#!/usr/bin/env python3
"""Почему каденция 30 дней хуже 7 у ZEC 2h B k1 (22.10.2026). docker VPS-2. Предсказания walk-forward — models/zkp_B_k1_c{7,14,30}/backtesting_predictions
(файл = окно обучения, время в имени = начало окна = конец обучения). На крестах EMA 5/20: прогноз головы `&-mae` против факта −MAE за 12 баров
(вход по открытию следующего бара, в ATR14 бара креста); IC Спирмена по возрасту модели; доля крестов выше порога гейта (квантиль 0.4 последних
100 крестов — как в движке, только по прогнозам этой каденции). Плюс сделки бэктеста (zl / zk zip) по возрасту модели на входе."""
import glob, json, zipfile, re
from pathlib import Path
import numpy as np, pandas as pd
M = Path("/freqtrade/models"); ZD = Path("/freqtrade/backtest_results/m2h/m2h"); DD = Path("/freqtrade/zldata/binance/futures")
d2 = pd.read_feather(DD / "ZEC_USDT_USDT-2h-futures.feather"); d2["date"] = pd.to_datetime(d2["date"], utc=True); d2 = d2.drop_duplicates("date").set_index("date").sort_index()
c = d2.close; e5, e20 = c.ewm(span=5, adjust=False).mean(), c.ewm(span=20, adjust=False).mean()
sp = np.sign(e5 - e20); cross = (sp != sp.shift()) & sp.ne(0) & sp.shift().ne(0)
tr = pd.concat([d2.high - d2.low, (d2.high - c.shift()).abs(), (d2.low - c.shift()).abs()], axis=1).max(axis=1); atr = tr.ewm(alpha=1 / 14, adjust=False).mean()
ev = pd.DataFrame({"dir": sp[cross]}); ev = ev[ev.index >= "2021-07-01"]
lo, hi, op = d2.low.to_numpy(), d2.high.to_numpy(), d2.open.to_numpy(); idx = {t: i for i, t in enumerate(d2.index)}
mae = []
for t, r in ev.iterrows():
    i = idx[t]
    if i + 13 >= len(d2): mae.append(np.nan); continue
    p0 = op[i + 1]; a = float(atr.iloc[i])
    m = (p0 - lo[i + 1:i + 13].min()) / a if r.dir > 0 else (hi[i + 1:i + 13].max() - p0) / a
    mae.append(-m)
ev["neg_mae"] = mae
def spear(x, y):
    k = np.isfinite(x) & np.isfinite(y)
    return pd.Series(x[k]).rank().corr(pd.Series(y[k]).rank()) if k.sum() > 10 else np.nan, int(k.sum())
def load(z):
    f = zipfile.ZipFile(z); n = [x for x in f.namelist() if x.endswith(".json") and "_config" not in x and "meta" not in x][0]
    d = json.loads(f.read(n)); return [t for s in d["strategy"].values() for t in s["trades"]]
out = {}
for cad in (7, 14, 30):
    rows = []
    for f in sorted(glob.glob(str(M / f"zkp_B_k1_c{cad}/backtesting_predictions/*_prediction.feather"))):
        w0 = pd.Timestamp(int(re.search(r"_(\d+)_prediction", f).group(1)), unit="s", tz="UTC")
        x = pd.read_feather(f); x["date"] = pd.to_datetime(x["date"], utc=True); x["age"] = (x["date"] - w0).dt.total_seconds() / 86400; rows.append(x[["date", "&-mae", "do_predict", "age"]])
    P = pd.concat(rows)
    # прогон каждого года начинается со своего окна → на одной дате может быть два прогноза; берём из окна с более поздним началом обучения (как в году торговли)
    P = P.sort_values(["date", "age"]).drop_duplicates("date", keep="first").set_index("date")
    E = ev.join(P, how="inner"); E = E[E.do_predict == 1]
    E["thr"] = E["&-mae"].shift(1).rolling(100, min_periods=15).quantile(0.4); E["pass"] = E["&-mae"] > E["thr"]
    bins = [0, 7, 14, 21, 31]
    E["agebin"] = pd.cut(E.age, bins, right=False, labels=["0–7", "7–14", "14–21", "21–30"])
    ic_all, n_all = spear(E["&-mae"].to_numpy(), E.neg_mae.to_numpy())
    print(f"\n== каденция {cad} дней: крестов с прогнозом {len(E)}; IC всех {ic_all:+.3f} (N {n_all}); прошло гейт {100*E['pass'].mean():.0f} %")
    for b, g in E.groupby("agebin", observed=True):
        ic, n = spear(g["&-mae"].to_numpy(), g.neg_mae.to_numpy())
        kept, cut = g[g["pass"]], g[~g["pass"] & g.thr.notna()]
        print(f"   возраст модели {b:>5} дн: крестов {n:4}, IC {ic:+.3f}, прошло гейт {100*g['pass'].mean():3.0f} %, факт −MAE прошедших {kept.neg_mae.mean():+.2f} / отсеянных {cut.neg_mae.mean():+.2f} ATR")
    for y in (2022, 2023, 2024, 2025, 2026):
        g = E[E.index.year == y]; ic, n = spear(g["&-mae"].to_numpy(), g.neg_mae.to_numpy()); out.setdefault(y, {})[cad] = ic
    # сделки бэктеста по возрасту модели на входе
    T = []
    for y in (2022, 2023, 2024, 2025, 2026):
        for t in load(ZD / f"zk_B_k1_c{cad}_L3_{y}.zip" if cad != 14 else ZD / f"zl_m_B_k1_c14_L3_{y}.zip"):
            o = pd.Timestamp(t["open_date"]).floor("2h") - pd.Timedelta(hours=2)
            T.append((P["age"].get(o, np.nan), float(t["profit_abs"])))
    T = pd.DataFrame(T, columns=["age", "pnl"]).dropna(); T["agebin"] = pd.cut(T.age, bins, right=False, labels=["0–7", "7–14", "14–21", "21–30"])
    s = T.groupby("agebin", observed=True).pnl.agg(["size", "sum", "mean"])
    print("   сделки по возрасту модели: " + " · ".join(f"{b}: {int(r['size'])} сд, Σ {r['sum']:+.0f}, ср {r['mean']:+.1f}" for b, r in s.iterrows()))
print("\nIC по годам (крест → −MAE 12 баров), каденция 7 / 14 / 30:")
for y, v in out.items(): print(f"   {y}: " + " / ".join(f"{v.get(c, np.nan):+.3f}" for c in (7, 14, 30)))
