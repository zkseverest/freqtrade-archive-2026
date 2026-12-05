#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_t3_months.py` (не меняется): логика та же — смотрится только 2026 (янв–авг), он одинаков у обеих пар
и классов (бриф §1.1: 2026 — вне отбора, во всех окнах); отличия — подписи «Эшелон 4» и пример запуска (монтирование как у GEN в `runs/_m2h_t4_chainA.sh`).
Исходная шапка: Эшелон 3 MACross-2h — 2026 по месяцам с ходом цены пары (копия `_m2h_t2_months.py` 15.10.2026; логика та же, бриф Tier2 §11.2 п. 3, 08.10.2026).

На конфиг: по месяцам 2026 (янв–авг) — Σ USDT, сделок, и ход цены пары за месяц, % (закрытие последнего 2h-бара месяца к закрытию
последнего бара прошлого месяца) + диапазон месяца (max/min − 1, %) — чтобы видеть, в каких месяцах (боковик / сползание) теряет вариант.
ЗАПУСК (docker VPS-2, /root/freqtrade-ai; монтирование как у GEN в `runs/_m2h_t4_chainA.sh` + data):
  B=/root/freqtrade-ai; docker run --rm --cpus=1 -v $B/analytics:/freqtrade/analytics -v $B/configs:/freqtrade/configs \
    -v $B/backtest_results:/freqtrade/backtest_results -v $B/data:/freqtrade/data --entrypoint python freqtrade-ai-freqtrade-freqai:latest \
    /freqtrade/analytics/runs/_m2h_t4_months.py --cfgs a b c
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import pandas as pd

ZDIR = Path("/freqtrade/backtest_results/m2h/m2h")
CDIR = Path("/freqtrade/configs/pairs/m2h")
DDIR = Path("/freqtrade/data/binance/futures")


def main() -> None:
    ap = argparse.ArgumentParser(description="Эшелон 4 MACross-2h: 2026 по месяцам и ход цены пары")
    ap.add_argument("--cfgs", nargs="+", required=True)
    a = ap.parse_args()
    for cfg in a.cfgs:
        pair = json.loads((CDIR / f"{cfg}.json").read_text())["exchange"]["pair_whitelist"][0]
        stem = pair.replace("/", "_").replace(":", "_")
        px = pd.read_feather(DDIR / f"{stem}-2h-futures.feather")
        px["date"] = pd.to_datetime(px["date"], utc=True)
        px = px[(px.date >= "2025-12-01") & (px.date < "2026-09-01")].set_index("date")
        mclose = px["close"].resample("ME").last()
        mchg = (mclose.pct_change() * 100).round(1)
        mrng = ((px["high"].resample("ME").max() / px["low"].resample("ME").min() - 1) * 100).round(1)
        z = ZDIR / f"{cfg}_2026.zip"
        tr = pd.DataFrame()
        if z.exists():
            with zipfile.ZipFile(z) as f:
                nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
                d = json.loads(f.read(nm))
            tr = pd.DataFrame([(t["close_date"], float(t["profit_abs"])) for s in d["strategy"].values() for t in s["trades"]],
                              columns=["close", "p"])
            tr["m"] = pd.to_datetime(tr["close"], utc=True).dt.strftime("%m")
        cells = []
        for ts in mclose.index[1:]:
            m = ts.strftime("%m")
            g = tr[tr.m == m] if len(tr) else tr
            s = float(g["p"].sum()) if len(g) else 0.0
            cells.append(f"{m}: {s:+.0f} ({len(g)}) · цена {mchg.loc[ts]:+.1f} % / диап. {mrng.loc[ts]:.0f} %")
        print(f"{cfg} [{pair.split('/')[0]}] — " + "; ".join(cells))


if __name__ == "__main__":
    main()
