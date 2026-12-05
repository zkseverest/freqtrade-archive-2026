#!/usr/bin/env python3
"""Связь квартального результата трендследящей базы с состоянием рынка в том же квартале (запрос пользователя 21.09.2026).

Вход: `season/bt_trades_panel_base.csv` (сделки баз-чемпионов 2h, 32 пары, 2021–2026) и `season/market_quarters.csv`
(метрики рынка пара × год × квартал). Единица наблюдения — пара × квартал.
Считается: Спирмен(PnL квартала, метрика рынка) по всем наблюдениям и внутри пары (ранги внутри пары); терцили метрики
внутри пары → средний PnL квартала, доля кварталов в плюсе; распределение кварталов Q1–Q4 по терцилям движения.

Запуск (VPS-2, docker): python3 /freqtrade/analytics/runs/_season_link.py --dir /freqtrade/analytics/runs/season
"""
from __future__ import annotations

import argparse
from pathlib import Path

import numpy as np
import pandas as pd

METRICS: tuple[tuple[str, str], ...] = (("swing", "крупнейшее направленное движение внутри квартала"), ("absret", "|ход квартала|"),
                                        ("rv", "реализованная волатильность"), ("er", "коэффициент эффективности"), ("vr7", "отношение дисперсий 7 дн."))


def md_table(df: pd.DataFrame) -> str:
    cols = [str(c) for c in df.columns]
    out = ["| " + " | ".join([df.index.name or ""] + cols) + " |", "|" + "---|" * (len(cols) + 1)]
    for idx, r in df.iterrows():
        out.append("| " + " | ".join([str(idx)] + [str(v) for v in r]) + " |")
    return "\n".join(out)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", default="/freqtrade/analytics/runs/season")
    a = ap.parse_args()
    d = Path(a.dir)
    P = pd.read_csv(d / "bt_trades_panel_base.csv")
    M = pd.read_csv(d / "market_quarters.csv")
    M["absret"] = M.ret.abs()
    g = P.groupby(["pair", "year", "q"]).agg(pnl=("pnl", "sum"), n=("pnl", "size")).reset_index()
    J = g.merge(M, on=["pair", "year", "q"], how="inner")
    md: list[str] = [f"## L1. Квартальный PnL базы против рынка того же квартала (пар {J.pair.nunique()}, наблюдений пара × квартал {len(J)})\n"]

    rows = {}
    for m, title in METRICS:
        x = J[[m, "pnl", "pair"]].dropna()
        rho_all = x[m].rank().corr(x.pnl.rank())
        rk = x.assign(a=x.groupby("pair")[m].rank(pct=True), b=x.groupby("pair").pnl.rank(pct=True))
        rho_in = rk.a.corr(rk.b)
        per_pair = x.groupby("pair").apply(lambda t: t[m].rank().corr(t.pnl.rank()) if len(t) >= 8 else np.nan).dropna()
        rows[f"{m} — {title}"] = {"Спирмен, все наблюдения": f"{rho_all:+.2f}", "Спирмен внутри пары": f"{rho_in:+.2f}",
                                  "пар с ρ > 0": f"{int((per_pair > 0).sum())} из {len(per_pair)}", "медиана ρ по парам": f"{per_pair.median():+.2f}"}
    t = pd.DataFrame(rows).T; t.index.name = "метрика рынка"
    md.append(md_table(t) + "\n")

    md.append("## L2. Терцили метрики внутри пары → результат квартала базы\n")
    for m, title in METRICS[:3]:
        x = J[[m, "pnl", "pair", "n"]].dropna().copy()
        x["terc"] = x.groupby("pair")[m].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=["низкий", "средний", "высокий"]))
        r = x.groupby("terc", observed=True).agg(кварталов=("pnl", "size"), средний_PnL=("pnl", "mean"), медиана_PnL=("pnl", "median"),
                                                 доля_в_плюсе=("pnl", lambda s: 100 * (s > 0).mean()), сделок_на_квартал=("n", "mean"))
        r = r.round(1); r.index.name = f"терциль: {m} — {title}"
        md.append(md_table(r) + "\n")

    md.append("## L3. В какой терциль движения (swing, внутри пары, все кварталы с 2018) попадали кварталы\n")
    S = M[M.year >= 2018][["pair", "year", "q", "swing", "absret", "rv"]].dropna().copy()
    for m in ("swing", "rv"):
        S[f"t_{m}"] = S.groupby("pair")[m].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=["низкий", "средний", "высокий"]))
        r = (S.groupby("q")[f"t_{m}"].value_counts(normalize=True).unstack() * 100).round(0)
        r.index = [f"Q{i}" for i in r.index]; r.index.name = f"{m}: доля пар×лет по терцилям, %"
        md.append(md_table(r) + "\n")
        by = (S[S.q == 4].groupby("year")[f"t_{m}"].value_counts(normalize=True).unstack() * 100).round(0)
        by.index.name = f"Q4 по годам, {m}: доля пар по терцилям, %"
        md.append(md_table(by) + "\n")
        by3 = (S[S.q == 3].groupby("year")[f"t_{m}"].value_counts(normalize=True).unstack() * 100).round(0)
        by3.index.name = f"Q3 по годам, {m}: доля пар по терцилям, %"
        md.append(md_table(by3) + "\n")
    (d / "link.md").write_text("\n".join(md), encoding="utf-8")
    print(f"наблюдений {len(J)} → {d / 'link.md'}")


if __name__ == "__main__":
    main()
