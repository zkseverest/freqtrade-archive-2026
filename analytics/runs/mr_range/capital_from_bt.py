"""
MR-Range: оценка капитала по узлу из результата freqtrade (zip 2026.x: сделки + ряд кошелька).

Для каждого результата: сделки и P&L по годам, одновременно открытые позиции (макс., p95/p99 по часам), маржа на пике
(Σ stake открытых сделок), просадка кошелька (mark-to-market по ряду `<stem>_<strategy>_wallet.feather`: абсолют, доля от
стартового баланса, длительность), оценки капитала при стейке `--stake`:
    необходимый  K_нео = стейк × p95 одновременных позиций + maxDD;
    достаточный  K_дос = стейк × макс. одновременных позиций + 2 × maxDD;
эффект лимита одновременных позиций (`--caps`): сделки, открывающиеся при заполненном лимите, отбрасываются (приближение:
цепочка по паре не пересчитывается, freqtrade при лимите может открыть на паре следующую сделку); стейк под заданный капитал
(`--capitals`): стейк по марже (все пиковые позиции помещаются) и по просадке (maxDD ≤ `--dd-limit` капитала), итоговая доходность.

    python3 capital_from_bt.py --zips /path/a.zip:label ... [--stake 100] [--dd-limit 0.4] [--caps 5 10 15 20 36] [--capitals 2000 5000 10000 20000]
"""
from __future__ import annotations

import argparse
import io
import json
import zipfile
from typing import Dict, List, Tuple

import numpy as np
import pandas as pd


def load_zip(path: str) -> Tuple[pd.DataFrame, pd.DataFrame, Dict]:
    """Сделки, ряд кошелька (total_quote по дате) и сводка стратегии из zip freqtrade."""
    stem = path.rsplit("/", 1)[-1][:-4]
    with zipfile.ZipFile(path) as zf:
        stats = json.loads(zf.read(f"{stem}.json"))
        strat = next(iter(stats["strategy"]))
        s = stats["strategy"][strat]
        w = pd.read_feather(io.BytesIO(zf.read(f"{stem}_{strat}_wallet.feather")))
    tr = pd.DataFrame(s["trades"])
    tr["open_ts"] = pd.to_datetime(tr["open_timestamp"], unit="ms", utc=True)
    tr["close_ts"] = pd.to_datetime(tr["close_timestamp"], unit="ms", utc=True)
    tr["year"] = tr["open_ts"].dt.year
    w["total_quote"] = w["rate"] * w["balance"]
    wallet = w.groupby("date")["total_quote"].sum().sort_index()
    return tr, wallet, {"strategy": strat, "start": s["starting_balance"], "mot": s.get("max_open_trades")}


def concurrency(tr: pd.DataFrame, stake: float) -> Tuple[pd.Series, pd.Series]:
    """Число открытых позиций и маржа (Σ stake) по часовой сетке."""
    if tr.empty:
        return pd.Series(dtype=int), pd.Series(dtype=float)
    idx = pd.date_range(tr["open_ts"].min().floor("h"), tr["close_ts"].max().ceil("h"), freq="1h")
    d_cnt = np.zeros(len(idx) + 1)
    d_mrg = np.zeros(len(idx) + 1)
    # сравнение в int64 нс UTC (tz-aware серии против индекса: избегаем ошибки naive/aware)
    # pandas 3 хранит единицы (ms/us/ns) в dtype — приводим всё к наивному UTC datetime64[ns] явно
    idx_ns = np.asarray(idx.tz_convert(None)).astype("datetime64[ns]").astype("int64")
    o_ns = np.asarray(tr["open_ts"].dt.tz_convert(None)).astype("datetime64[ns]").astype("int64")
    c_ns = np.asarray(tr["close_ts"].dt.tz_convert(None)).astype("datetime64[ns]").astype("int64")
    a = np.searchsorted(idx_ns, o_ns, side="right") - 1
    b = np.searchsorted(idx_ns, c_ns, side="left")
    a = np.clip(a, 0, len(idx) - 1)
    b = np.clip(b, 0, len(idx))
    np.add.at(d_cnt, a, 1)
    np.add.at(d_cnt, b, -1)
    np.add.at(d_mrg, a, tr["stake_amount"].values)
    np.add.at(d_mrg, b, -tr["stake_amount"].values)
    return pd.Series(np.cumsum(d_cnt[:-1]).astype(int), index=idx), pd.Series(np.cumsum(d_mrg[:-1]), index=idx)


def max_dd(eq: pd.Series) -> Tuple[float, int]:
    """Максимальная просадка (абсолют) и наибольшая длительность «под водой» в днях."""
    run_max = eq.cummax()
    dd = run_max - eq
    under = (dd > 0).astype(int)
    # длительность: серии подряд идущих точек под водой → в днях по индексу
    best, start = 0, None
    for t, u in zip(eq.index, under.values):
        if u and start is None:
            start = t
        elif not u and start is not None:
            best = max(best, (t - start).days)
            start = None
    if start is not None:
        best = max(best, (eq.index[-1] - start).days)
    return float(dd.max()), best


def cap_sim(tr: pd.DataFrame, cap: int) -> pd.DataFrame:
    """Отбросить сделки, открывающиеся при `cap` уже открытых (приближение лимита max_open_trades)."""
    t = tr.sort_values("open_ts").reset_index(drop=True)
    keep = np.zeros(len(t), dtype=bool)
    active: List[pd.Timestamp] = []
    for i, (o, c) in enumerate(zip(t["open_ts"], t["close_ts"])):
        active = [x for x in active if x > o]
        if len(active) < cap:
            keep[i] = True
            active.append(c)
    return t[keep]


def daily_equity(tr: pd.DataFrame) -> pd.Series:
    """Накопленный P&L по дням закрытия (для просадки при лимите позиций — приближение к mark-to-market)."""
    d = tr.groupby(tr["close_ts"].dt.floor("D"))["profit_abs"].sum()
    return d.cumsum()


def pf(x: pd.Series) -> float:
    gp, gl = x[x > 0].sum(), -x[x < 0].sum()
    return gp / gl if gl > 0 else float("inf")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zips", nargs="+", required=True, help="путь.zip:метка")
    ap.add_argument("--stake", type=float, default=100.0)
    ap.add_argument("--dd-limit", type=float, default=0.4)
    ap.add_argument("--caps", nargs="*", type=int, default=[5, 10, 15, 20, 36])
    ap.add_argument("--capitals", nargs="*", type=float, default=[2000, 5000, 10000, 20000])
    a = ap.parse_args()
    L: List[str] = ["# Капитал по узлам (результаты freqtrade, стейк 100 × плечо 3, max_open_trades 36, кошелёк 20 000)", ""]
    for item in a.zips:
        path, label = item.split(":", 1)
        tr, wallet, meta = load_zip(path)
        years = sorted(tr["year"].unique())
        cnt, mrg = concurrency(tr, a.stake)
        dd_abs, dd_days = max_dd(wallet)
        n_years = len(years)
        sum_year = tr["profit_abs"].sum() / n_years
        k_nec = a.stake * float(np.percentile(cnt.values, 95)) + dd_abs
        k_suf = a.stake * float(cnt.max()) + 2 * dd_abs
        L.append(f"## {label} — {meta['strategy']}, {path.rsplit('/', 1)[-1]}")
        L.append("")
        L.append(f"- Сделок {len(tr)}, Σ {tr['profit_abs'].sum():.0f} USDT ({sum_year:.0f}/год), PF {pf(tr['profit_abs']):.2f}; "
                 f"кошелёк: старт {meta['start']:.0f}, maxDD {dd_abs:.0f} USDT ({dd_abs / meta['start']:.1%} от старта), под водой до {dd_days} дн.")
        L.append(f"- Одновременно открытых позиций (по часам): среднее {cnt.mean():.1f}, p95 {np.percentile(cnt.values, 95):.0f}, "
                 f"p99 {np.percentile(cnt.values, 99):.0f}, максимум {cnt.max()}; маржа на пике {mrg.max():.0f} USDT; "
                 f"доля часов без позиций {(cnt == 0).mean():.0%}.")
        L.append(f"- **Капитал при стейке {a.stake:.0f}:** необходимый {k_nec:.0f} USDT (p95 позиций × стейк + maxDD) → {sum_year / k_nec:.0%}/год, "
                 f"maxDD {dd_abs / k_nec:.0%}; достаточный {k_suf:.0f} USDT (макс. позиций × стейк + 2 × maxDD) → {sum_year / k_suf:.0%}/год, maxDD {dd_abs / k_suf:.0%}.")
        L.append("")
        L.append("| год | N | Σ | PF | макс. позиций | p95 позиций | maxDD кошелька (год) |")
        L.append("|---|---:|---:|---:|---:|---:|---:|")
        for y in years:
            ty = tr[tr["year"] == y]
            cy = cnt[cnt.index.year == y]
            wy = wallet[wallet.index.year == y]
            ddy = max_dd(wy)[0] if len(wy) else float("nan")
            L.append(f"| {y} | {len(ty)} | {ty['profit_abs'].sum():.0f} | {pf(ty['profit_abs']):.2f} | {cy.max() if len(cy) else 0} | "
                     f"{np.percentile(cy.values, 95) if len(cy) else 0:.0f} | {ddy:.0f} |")
        L.append("")
        L.append("| лимит позиций | сделок | Σ | доля Σ | PF | maxDD (по дням закрытия) | капитал = лимит × стейк + 2 × maxDD | доход/год к капиталу |")
        L.append("|---:|---:|---:|---:|---:|---:|---:|---:|")
        base_sum = tr["profit_abs"].sum()
        for c in a.caps:
            tc = cap_sim(tr, c)
            ddc = max_dd(daily_equity(tc))[0]
            kc = c * a.stake + 2 * ddc
            L.append(f"| {c} | {len(tc)} | {tc['profit_abs'].sum():.0f} | {tc['profit_abs'].sum() / base_sum:.0%} | {pf(tc['profit_abs']):.2f} | {ddc:.0f} | "
                     f"{kc:.0f} | {tc['profit_abs'].sum() / n_years / kc:.0%} |")
        L.append("")
        L.append(f"| капитал | стейк по марже (K / макс. позиций {cnt.max()}) | стейк по просадке (maxDD ≤ {a.dd_limit:.0%} K) | стейк = min | доход/год | maxDD |")
        L.append("|---:|---:|---:|---:|---:|---:|")
        for K in a.capitals:
            s_m = K / cnt.max()
            s_d = a.dd_limit * K * a.stake / dd_abs
            s = min(s_m, s_d)
            L.append(f"| {K:.0f} | {s_m:.0f} | {s_d:.0f} | {s:.0f} | {sum_year * s / a.stake / K:.0%} | {dd_abs * s / a.stake / K:.0%} |")
        L.append("")
    print("\n".join(L))


if __name__ == "__main__":
    main()
