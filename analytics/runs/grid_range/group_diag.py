"""
Grid-Range: чем «убыточная группа» пар отличается от остальных (указание пользователя 12.10 21:10). Сравнение по характеристикам рынка
(ядро `grid_range`, 2022–2025) и по сделкам узла стенда; плацебо группы — Σ случайных групп того же размера.

    bash runs/run_py.sh analytics/runs/grid_range/group_diag.py --trades analytics/runs/grid_range/out/<tag>/trades.feather --node 0 \
        --group HBAR BNB ZEC BTC ADA ETH --out analytics/runs/grid_range/out/<tag>/group_diag.md [--grid '{...}'] [--draws 500]
Характеристики на пару (медианы по барам 2022–2025): ATR % (2h), ранг ATR % 365 д, ширина области стоимости (VAH−VAL)/ATR, доля баров в балансе (in_va),
доля баров с ранг ATR ≥ 0.5, частота возвратов в ленту (bb) и пин-баров (на сторону в год), ADX14, ранг ER, доля дней с |дневным ходом| > 3 %, корреляция
дневных доходностей с BTC. По сделкам узла: N, WR, PF, стоп %, ног/сделку, медиана часов, Σ по годам, доля сделок с 4 ногами и их Σ.
"""
from __future__ import annotations

import argparse
import json
import os
import warnings

import numpy as np
import pandas as pd

warnings.filterwarnings("ignore")
import sys  # noqa: E402

sys.path.insert(0, "/home/dev/trade")
from analytics.signals import grid_range as gc  # noqa: E402

DATA = "/home/dev/trade/user-data-ai/data/binance/futures"
PAIRS_ALL = ("1000SHIB 1INCH AAVE ADA ARPA ATOM AVAX BAND BCH BNB BTC DASH DOGE DOT EGLD ENJ ETH FIL HBAR IOTA LINK LTC NEAR OP "
             "POL QTUM SOL SUI SUSHI TAO TRX UNI XLM XMR XRP ZEC").split()


def pair_features(pair: str, p: dict, y0: int, y1: int, btc_daily: pd.Series | None) -> dict:
    df = pd.read_feather(f"{DATA}/{pair}_USDT_USDT-2h-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.sort_values("date").reset_index(drop=True)
    ind = gc.build_indicators(df, "2h", p)
    sub = (df["date"].dt.year >= y0) & (df["date"].dt.year <= y1)
    yrs = max(1, (y1 - y0 + 1))
    lm, sm = gc.entry_masks(df, ind, {"trigger": "bb", "mean_mode": "sma20"})
    d = df.set_index("date")["close"].resample("1D").last().pct_change()
    corr = float(d.corr(btc_daily)) if btc_daily is not None else np.nan
    out = {"pair": pair,
           "atr_pct": float(ind.loc[sub, "atr_pct"].median()),
           "vol_rank": float(ind.loc[sub, "vol_rank_365"].mean()),
           "vol_ge05": float((ind.loc[sub, "vol_rank_365"] >= 0.5).mean()),
           "va_w_atr": float(((ind["g_vah"] - ind["g_val"]) / ind["atr14"])[sub].median()),
           "in_va": float(ind.loc[sub, "in_va"].mean()),
           "bb_per_yr": float((lm | sm)[sub].sum() / yrs),
           "pin_per_yr": float((ind["pin_l"] | ind["pin_s"])[sub].sum() / yrs),
           "adx": float(ind.loc[sub, "adx14"].median()),
           "er_rank": float(ind.loc[sub, "er_rank"].median()),
           "big_days": float((d[(d.index.year >= y0) & (d.index.year <= y1)].abs() > 0.03).mean()),
           "corr_btc": corr}
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--trades", required=True)
    ap.add_argument("--node", type=int, default=0)
    ap.add_argument("--group", nargs="+", required=True)
    ap.add_argument("--grid", default="{}")
    ap.add_argument("--years", default="2022-2025")
    ap.add_argument("--draws", type=int, default=500)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    y0, y1 = (int(x) for x in a.years.split("-"))
    p = dict(gc.DEFAULTS)
    p.update(json.loads(a.grid))
    btc = pd.read_feather(f"{DATA}/BTC_USDT_USDT-2h-futures.feather")
    btc["date"] = pd.to_datetime(btc["date"], utc=True)
    btc_daily = btc.set_index("date")["close"].resample("1D").last().pct_change()
    feats = pd.DataFrame([pair_features(pr, p, y0, y1, btc_daily) for pr in PAIRS_ALL]).set_index("pair")
    t = pd.read_feather(a.trades)
    t = t[t["node"] == a.node].copy()
    grp = set(a.group)
    t["grp"] = np.where(t["pair"].isin(grp), "группа", "остальные")

    def tstats(g: pd.DataFrame) -> dict:
        gp = g["pnl"]
        full = g[g["entries"] >= 4]
        return {"N": len(g), "WR": 100 * (gp > 0).mean(), "PF": gp[gp > 0].sum() / max(1e-9, -gp[gp < 0].sum()), "stop%": 100 * (g["reason"] == "stop").mean(),
                "ног": g["entries"].mean(), "мед.ч": g["dur_h"].median(), "Σ": gp.sum(), "N/пару/год": len(g) / max(1, g["pair"].nunique()) / (y1 - y0 + 1),
                "4 ног %": 100 * len(full) / max(1, len(g)), "Σ 4 ног": full["pnl"].sum(), "ход ср. %": g["move_pct"].abs().median(),
                **{f"Σ {y}": gp[g["year"] == y].sum() for y in range(y0, y1 + 1)}}
    lines = [f"# Группа {' '.join(sorted(grp))} против остальных · узел {a.node} · {os.path.basename(os.path.dirname(a.trades))}", "",
             "## Характеристики рынка (медианы по барам 2022–2025; группа / остальные — медианы по парам)", "",
             "| признак | группа | остальные | группа / остальные |", "|---|---:|---:|---:|"]
    fg = feats.loc[feats.index.isin(grp)]
    fo = feats.loc[~feats.index.isin(grp)]
    names = {"atr_pct": "ATR % (2h), медиана", "vol_rank": "ранг ATR % 365 д, среднее", "vol_ge05": "доля баров с рангом ATR ≥ 0.5", "va_w_atr": "ширина области стоимости / ATR",
             "in_va": "доля баров в балансе", "bb_per_yr": "возвратов в ленту (на пару в год)", "pin_per_yr": "пин-баров (на пару в год)", "adx": "ADX14 медиана",
             "er_rank": "ранг ER медиана", "big_days": "доля дней с |ход| > 3 %", "corr_btc": "корреляция дневных доходностей с BTC"}
    for k, nm in names.items():
        g_, o_ = fg[k].median(), fo[k].median()
        lines.append(f"| {nm} | {g_:.3f} | {o_:.3f} | {g_ / o_ if o_ else np.nan:.2f} |")
    lines += ["", "## По парам (признаки)", "", "| пара | группа | " + " | ".join(names.values()) + " |", "|---|---|" + "---:|" * len(names)]
    for pr, row in feats.sort_values("atr_pct").iterrows():
        lines.append(f"| {pr} | {'✓' if pr in grp else ''} | " + " | ".join(f"{row[k]:.3f}" for k in names) + " |")
    lines += ["", "## Сделки узла: группа против остальных", "", "| метрика | группа | остальные |", "|---|---:|---:|"]
    sg, so = tstats(t[t["grp"] == "группа"]), tstats(t[t["grp"] == "остальные"])
    for k in sg:
        lines.append(f"| {k} | {sg[k]:.2f} | {so[k]:.2f} |")
    # плацебо группы: Σ случайных групп того же размера
    rng = np.random.default_rng(42)
    per_pair = t.groupby("pair")["pnl"].sum()
    pairs = per_pair.index.to_numpy()
    k = len([x for x in pairs if x in grp])
    real = float(per_pair[per_pair.index.isin(grp)].sum())
    draws = np.array([per_pair[rng.choice(pairs, size=k, replace=False)].sum() for _ in range(a.draws)])
    lines += ["", f"## Плацебо группы: Σ {a.draws} случайных групп из {k} пар", "",
              f"- Σ группы {real:.0f}; случайные группы p5 {np.percentile(draws, 5):.0f} / p50 {np.percentile(draws, 50):.0f} / p95 {np.percentile(draws, 95):.0f}; "
              f"доля случайных групп хуже группы: {100 * (draws <= real).mean():.1f} % (≤ 5 % — группа хуже случайной)"]
    # связь признаков с результатом по всем парам (ранговая корреляция)
    lines += ["", "## Связь признаков пары с Σ узла (ранговая корреляция по 36 парам)", "", "| признак | ρ Спирмена |", "|---|---:|"]
    joined = feats.join(per_pair.rename("sum"), how="inner")
    for kk, nm in names.items():
        rho = joined[[kk, "sum"]].corr(method="spearman").iloc[0, 1]
        lines.append(f"| {nm} | {rho:+.2f} |")
    text = "\n".join(lines)
    os.makedirs(os.path.dirname(a.out) or ".", exist_ok=True)
    open(a.out, "w").write(text)
    print(text)


if __name__ == "__main__":
    main()
