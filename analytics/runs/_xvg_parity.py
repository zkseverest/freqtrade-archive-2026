"""
Паритет `vol_rank` движка (строки VOLSTATE из логов бэктеста VPS-2) с локальным расчётом по
формуле `user-data-ai/analysis/xlm_regime_map/vol_at_entry.py` на полной истории XLM 4h
(бриф XLM VolState §5.A6).

Использование: python3 analytics/runs/_xvg_parity.py <файл со строками VOLSTATE> [<ещё файлы>]
Вывод: число строк, max|Δ|, число расхождений > 1e-4, распределение по квинтилям.
"""
from __future__ import annotations

import re
import sys

import numpy as np
import pandas as pd

FEATHER = "/home/dev/trade/user-data-ai/data/binance/futures/XLM_USDT_USDT-4h-futures.feather"
RX = re.compile(r"VOLSTATE (\w+) (\S+) dir=([+-]\d) vr=(\S+)(?: rb=(\S+))? ml=(\S+) gate=(\d)")


def local_vol_rank() -> pd.Series:
    """Формула vol_at_entry.py 1:1 (ATR%-14, ранг за 6·365 баров, min 6·90)."""
    df = pd.read_feather(FEATHER)
    df["date"] = pd.to_datetime(df["date"], utc=True)
    df = df.set_index("date").sort_index()
    tr_ = pd.concat([df["high"] - df["low"], (df["high"] - df["close"].shift()).abs(),
                     (df["low"] - df["close"].shift()).abs()], axis=1).max(axis=1)
    atr_pct = tr_.rolling(14).mean() / df["close"] * 100
    return atr_pct.rolling(6 * 365, min_periods=6 * 90).rank(pct=True)


def main() -> None:
    rows = []
    for path in sys.argv[1:]:
        for line in open(path, encoding="utf-8"):
            m = RX.search(line)
            if m:
                # год прогона: из префикса `grep -H` (`..._2023.txt:`) либо из имени файла
                ym = re.search(r"_(20\d\d)\.txt:", line) or re.search(r"_(20\d\d)\.txt", path)
                rows.append(dict(tag=m.group(1), date=m.group(2), dir=int(m.group(3)),
                                 vr=float(m.group(4)) if m.group(4) != "nan" else np.nan,
                                 ml=m.group(6), gate=int(m.group(7)), src=path,
                                 run_year=float(ym.group(1)) if ym else np.nan))
    t = pd.DataFrame(rows)
    if t.empty:
        print("строк VOLSTATE не найдено"); return
    t["date"] = pd.to_datetime(t["date"], utc=True)
    # прогрев: в логе прогона за год Y есть кресты и ДО Y (startup) — там окно ранга неполное
    # по построению; сверяем только бары внутри года прогона (год — из имени файла `_YYYY.txt`)
    yr = t["run_year"]
    t = t[yr.isna() | (t["date"].dt.year == yr)]
    t = t.drop_duplicates(["tag", "date", "run_year"])
    ref = local_vol_rank()
    t["vr_local"] = ref.reindex(t["date"]).to_numpy()
    t["d"] = (t["vr"] - t["vr_local"]).abs()
    print(f"строк {len(t)} · с ранга {t.date.min()} по {t.date.max()} · лонг/шорт "
          f"{int((t.dir > 0).sum())}/{int((t.dir < 0).sum())}")
    print(f"max|Δ| = {np.nanmax(t.d):.6f} · расхождений > 1e-4: {int((t.d > 1e-4).sum())} · "
          f"NaN в движке: {int(t.vr.isna().sum())} · NaN локально: {int(t.vr_local.isna().sum())}")
    t["q"] = pd.cut(t["vr"], [0, .2, .4, .6, .8, 1.0], labels=["Q1", "Q2", "Q3", "Q4", "Q5"],
                    include_lowest=True)
    t["year"] = t.date.dt.year
    print("кресты по годам × квинтиль (все сигналы, до ML):")
    print(t.pivot_table(index="year", columns="q", values="dir", aggfunc="count",
                        observed=False).fillna(0).astype(int).to_string())
    print("лонг-кресты с vr>0.80 по годам:",
          t[(t.dir > 0) & (t.vr > 0.80)].groupby("year").size().to_dict())
    if (t.d > 1e-4).any():
        print(t[t.d > 1e-4].head(10).to_string())


if __name__ == "__main__":
    main()
