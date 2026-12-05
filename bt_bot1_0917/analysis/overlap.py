"""Почему live и бэктест расходятся при одинаковом числе сделок:
1) какая доля сделок общая, 2) сколько денег в совпавших и в несовпавших,
3) воспроизводит ли себя сам бэктест (два прогона, отличие только в случайном сиде),
4) сколько сигналов стоит вплотную к порогу входа."""
from __future__ import annotations

import glob
import json
import zipfile

import numpy as np
import pandas as pd

W = "/w"
PER = {"p1": ("2026-06-23", "2026-08-24"), "p2": ("2026-08-24", "2026-09-14")}
pd.set_option("display.width", 240)


def load(tag: str) -> pd.DataFrame:
    z = sorted(glob.glob(f"{W}/results/{tag}/backtest-result-*.zip"))[-1]
    with zipfile.ZipFile(z) as zf:
        n = [x for x in zf.namelist() if x.endswith(".json") and "_config" not in x and "meta" not in x][0]
        t = pd.DataFrame(json.loads(zf.read(n))["strategy"]["PPRFreqAI_TC_F0nf"]["trades"])
    t["open_date"] = pd.to_datetime(t["open_date"], utc=True)
    t["is_short"] = t["is_short"].astype(int)
    return t.rename(columns={"profit_abs": "pnl"})[["pair", "is_short", "open_date", "pnl"]]


def cut(t: pd.DataFrame, per: str) -> pd.DataFrame:
    a, b = (pd.Timestamp(x, tz="UTC") for x in PER[per])
    return t[(t.open_date >= a) & (t.open_date < b)].reset_index(drop=True)


def compare(A: pd.DataFrame, B: pd.DataFrame, na: str, nb: str, tol_h: float = 2.0) -> None:
    """Сопоставление сделок: та же пара, то же направление, вход в пределах ±tol_h часов."""
    used: set[int] = set()
    pa, pb = [], []
    for _, r in A.iterrows():
        c = B[(B.pair == r.pair) & (B.is_short == r.is_short) & (~B.index.isin(used))]
        if c.empty:
            continue
        dt = (c.open_date - r.open_date).abs().dt.total_seconds() / 3600
        j = dt.idxmin()
        if dt[j] <= tol_h:
            used.add(j)
            pa.append(r.pnl)
            pb.append(B.loc[j, "pnl"])
    pa, pb = np.array(pa), np.array(pb)
    ua = A.pnl.sum() - pa.sum()
    ub = B.pnl.sum() - pb.sum()
    print(f"\n{na} ({len(A)} сделок, {A.pnl.sum():+.1f}) ↔ {nb} ({len(B)} сделок, {B.pnl.sum():+.1f})")
    print(f"  общих сделок: {len(pa)} = {100 * len(pa) / len(A):.0f} % от «{na}» / {100 * len(pa) / max(len(B), 1):.0f} % от «{nb}»")
    print(f"  деньги в общих сделках: {na} {pa.sum():+.1f} | {nb} {pb.sum():+.1f} | расхождение {pa.sum() - pb.sum():+.1f}")
    print(f"  деньги в НЕобщих сделках: {na} {ua:+.1f} ({len(A) - len(pa)} шт.) | {nb} {ub:+.1f} ({len(B) - len(pa)} шт.)")
    if len(pa):
        print(f"  медиана |разницы| по общим сделкам: {np.median(np.abs(pa - pb)):.2f} USDT")


for per in ("p1", "p2"):
    print(f"\n{'=' * 30} период {per}: {PER[per][0]} – {PER[per][1]} {'=' * 30}")
    live = pd.read_csv(f"{W}/analysis/bot1_trades_final.csv")
    live["open_date"] = pd.to_datetime(live["open_date"], utc=True, format="mixed")
    live = live[live.is_open == 0].rename(columns={"close_profit_abs": "pnl"})[["pair", "is_short", "open_date", "pnl"]]
    live = cut(live, per)
    f42, f44, f46 = (cut(load(t), per) for t in (f"full_{per}", f"full_{per}_s44", f"full_{per}_s46"))
    z42 = cut(load(f"live_{per}"), per)
    compare(live, f42, "LIVE", "бэктест, исправные данные (сид 42)")
    compare(live, z42, "LIVE", "бэктест, данные как у бота (сид 42)")
    compare(f42, f44, "бэктест сид 42", "бэктест сид 44 (всё остальное идентично)")
    compare(f44, f46, "бэктест сид 44", "бэктест сид 46 (всё остальное идентично)")
    compare(f42, z42, "бэктест исправные данные", "бэктест данные как у бота")
    # согласие знака по парам
    for nm, B in (("исправные данные", f42), ("как у бота", z42), ("сид 44", f44)):
        a = live.groupby("pair").pnl.sum()
        b = B.groupby("pair").pnl.sum().reindex(a.index).fillna(0)
        print(f"  знак PnL по парам совпал с LIVE ({nm}): {int((np.sign(a) == np.sign(b)).sum())} из {len(a)}")

# насколько сигналы стоят близко к порогу
print(f"\n{'=' * 30} близость к порогу входа {'=' * 30}")
hp = pd.read_pickle(f"{W}/analysis/historic_predictions.pkl")
P = pd.concat([d.assign(pair=p) for p, d in hp.items()])
P = P[(P.do_predict == 1)]
t1 = P["&-fwd_sharpe"].abs()
t2 = P["&-dt_regime_persistence"]
print(f"порог направления 0.05: |прогноз| в коридоре 0.04–0.06 — {100 * t1.between(0.04, 0.06).mean():.1f} % часов, "
      f"разброс прогноза (ст.откл.) {P['&-fwd_sharpe'].std():.3f}")
print(f"порог режима 0.9: прогноз в коридоре 0.88–0.92 — {100 * t2.between(0.88, 0.92).mean():.1f} % часов, "
      f"разброс {t2.std():.3f}")
print(f"доля часов, где оба фильтра открыты: {100 * ((t1 > 0.05) & (t2 > 0) & (t2 < 0.9)).mean():.1f} %")
