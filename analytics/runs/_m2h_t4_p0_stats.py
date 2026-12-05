#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 (19.10.2026) — КОПИЯ `_m2h_pairs_p0_stats.py` (исходник не меняется) для эшелона 4 (OP, SUI):
IS-годы — по паре (окно без ML из `_m2h_t4_win.py`: OP 2023–2025, SUI 2024–2025) вместо общих 2022–2025 — в покрытии истории
и в `min_IS` крестов (К0 ≥ 40 крестов/год в IS-годах пары). Остальное как в исходнике.

Бриф MACross2h_Pairs (24.09.2026), фаза 0 — скрин пары без ML (журнал `MACross_2h_Pairs_Research.md` §4, фаза 0).

По каждой паре эшелона на 2h-данных VPS-2:
  • история: начало и конец 2h-данных, покрытие IS-годов 2022–2025 (К0: четыре года);
  • кресты в год: e/s/w × {5/20, 8/34, 10/40, 10/50, 12/48, 20/100} по годам 2022–2026 (К0: ≥ 40 крестов/год на кресте каркаса);
  • NATR 14 (ATR движка / close, %) — медиана по годам;
  • корреляция 2h лог-доходностей 2024-01 … 2026-08 с ZEC и между парами эшелона (К4).
Выход: CSV в `analytics/runs/m2h/pairs/p0/` + печать компактных таблиц.
Запуск (docker на VPS-2):
  docker run --rm -v /root/freqtrade-ai/analytics:/freqtrade/analytics \
    -v /root/freqtrade-ai/strategies_macross2h:/freqtrade/user_data/strategies_macross2h -v /root/freqtrade-ai/data:/freqtrade/data \
    --entrypoint python IMG /freqtrade/analytics/runs/_m2h_pairs_p0_stats.py --pairs IOTA HBAR BCH DOT NEAR BAND
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

CROSSES = ((5, 20), (8, 34), (10, 40), (10, 50), (12, 48), (20, 100))
KINDS = ("ema", "sma", "wma")
YEARS = (2022, 2023, 2024, 2025, 2026)


def load(data_dir: Path, pair: str, tf: str = "2h") -> pd.DataFrame:
    """OHLCV пары (futures feather freqtrade), даты в UTC."""
    df = pd.read_feather(data_dir / f"{pair}_USDT_USDT-{tf}-futures.feather")
    df["date"] = pd.to_datetime(df["date"], utc=True)
    return df.sort_values("date").reset_index(drop=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--pairs", nargs="+", required=True)
    ap.add_argument("--ref", default="ZEC")
    ap.add_argument("--data-dir", default="/freqtrade/data/binance/futures")
    ap.add_argument("--strat-dir", default="/freqtrade/user_data/strategies_macross2h")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/pairs/p0")
    a = ap.parse_args()
    sys.path.insert(0, a.strat_dir)
    sys.path.insert(0, str(Path(__file__).resolve().parent))
    from signals._ma_cross_core import atr as ma_atr, cross_dir
    from _m2h_t4_win import is_years

    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    dd = Path(a.data_dir)
    hist, cr_rows, natr_rows, rets = [], [], [], {}
    for p in a.pairs + [a.ref]:
        df = load(dd, p)
        yrs = df["date"].dt.year
        isy = is_years(p, False) if p != a.ref else (2022, 2023, 2024, 2025)
        full = [y for y in isy if (yrs == y).sum() >= 4300]   # ≥ 98 % баров года
        hist.append({"pair": p, "start": df["date"].iloc[0].strftime("%Y-%m-%d"), "end": df["date"].iloc[-1].strftime("%Y-%m-%d"),
                     "bars": len(df), "IS_years": "-".join(map(str, isy)), "IS_full_years": len(full),
                     "K0_history": "✔" if len(full) == len(isy) else f"✘ ({full})"})
        natr = ma_atr(df) / df["close"] * 100.0
        natr_rows.append({"pair": p, **{str(y): round(float(natr[yrs == y].median()), 2) for y in YEARS}})
        r = np.log(df.set_index("date")["close"]).diff()
        rets[p] = r[(r.index >= "2024-01-01") & (r.index < "2026-09-01")]
        if p == a.ref:
            continue
        for k in KINDS:
            for s, l in CROSSES:
                cd = cross_dir(df, s, l, k).to_numpy(float)
                row = {"pair": p, "cross": f"{k[0]}{s}/{l}"}
                for y in YEARS:
                    row[str(y)] = int((cd[(yrs == y).to_numpy()] != 0).sum())
                row["min_IS"] = min(row[str(y)] for y in isy)
                cr_rows.append(row)
    H, C, N = pd.DataFrame(hist), pd.DataFrame(cr_rows), pd.DataFrame(natr_rows)
    R = pd.DataFrame(rets).dropna(how="all").corr().round(2)
    H.to_csv(out / "p0_history.csv", index=False)
    C.to_csv(out / "p0_crosses.csv", index=False)
    N.to_csv(out / "p0_natr.csv", index=False)
    R.to_csv(out / "p0_corr.csv")
    pd.set_option("display.width", 200)
    print("=== история 2h ===\n" + H.to_string(index=False))
    print("\n=== NATR 14, медиана по годам, % ===\n" + N.to_string(index=False))
    print("\n=== корреляция 2h лог-доходностей 2024-01…2026-08 ===\n" + R.to_string())
    piv = C.pivot(index="cross", columns="pair", values="min_IS")
    print("\n=== кресты: МИНИМУМ по IS-годам пары (OP 2023–2025, SUI 2024–2025; К0 ≥ 40) ===\n" + piv.to_string())


if __name__ == "__main__":
    main()
