"""
Ветка MACross-2H — сводка по СПИСКУ ЗАДАНИЯ (20 пар §0) на стенде freqtrade.

Батч `m2v0`: каждая пара со СВОЕЙ версией из таблицы пользователя (крест · SL/TP · горизонт),
6 лет, `--timeframe-detail 1h`, одна позиция на пару (max_open_trades = 1).

Выход: по каждой паре N / USDT / PF по годам стенда, рядом — числа карты §0 (тот же вариант,
режим «вход на каждом кресте»), и аннотации, которые по решению пользователя 04.09.2026 НЕ
фильтруют список, а стоят рядом: мощность (сделок/год в IS) и перестановочный тест p90.

ЗАПУСК (VPS-2)
  python3 analytics/runs/_m2h_v0_report.py --runs /freqtrade/runs/m2v0/m2h \
      --out /freqtrade/analytics/runs/m2h/v0_report
"""
from __future__ import annotations

import argparse
import re
from pathlib import Path

import numpy as np
import pandas as pd

IS_YEARS: tuple[int, ...] = (2022, 2023, 2024, 2025)
PAIR_OF: dict[str, str] = {
    "atom": "ATOM", "dot": "DOT", "iota": "IOTA", "sol": "SOL", "link": "LINK",
    "xlm": "XLM", "1inch": "1INCH", "1000shib": "1000SHIB", "zec": "ZEC", "egld": "EGLD",
    "qtum": "QTUM", "hbar": "HBAR", "near": "NEAR", "avax": "AVAX", "bnb": "BNB",
    "ada": "ADA", "dash": "DASH", "op": "OP", "enj": "ENJ", "aave": "AAVE",
}
VERSION: dict[str, str] = {
    "ATOM": "e5/20 2.5/5 h96", "DOT": "e5/20 1.5/6 h96", "IOTA": "e5/20 2/4 h96",
    "SOL": "e5/20 1.5/6 h96", "LINK": "e8/34 1/6 h96", "XLM": "e10/50 2/6 h96",
    "1INCH": "e8/34 1/6 h96", "1000SHIB": "e5/20 2/6 h96", "ZEC": "e5/20 2.5/5 h96",
    "EGLD": "e8/34 1/6 h96", "QTUM": "e8/34 1/6 h96", "HBAR": "e5/20 1.5/6 h96",
    "NEAR": "e5/20 1.5/4 h96", "AVAX": "e8/34 2/6 h96", "BNB": "e8/34 3/6 h48",
    "ADA": "e5/20 0.75/4 h96", "DASH": "e5/20 2/6 h96", "OP": "e8/34 0.75/6 h48",
    "ENJ": "e8/34 1.5/6 h96", "AAVE": "e20/100 0.75/6 h96",
}
# перестановочный тест на числах карты (режим all), p из §6.1/§6.3 журнала — АННОТАЦИЯ
PERM_P: dict[str, float] = {
    "ATOM": 0.96, "DOT": 0.085, "IOTA": 0.995, "SOL": 0.11, "LINK": 0.185, "XLM": 1.0,
    "1INCH": 0.98, "1000SHIB": 0.40, "ZEC": 1.0, "EGLD": 0.60, "QTUM": 0.375,
    "HBAR": 0.955, "NEAR": 1.0, "AVAX": 0.000, "BNB": 1.0, "ADA": 0.89, "DASH": 1.0,
    "OP": 0.835, "ENJ": 1.0, "AAVE": 1.0,
}


def val(text: str, key: str) -> float | None:
    """Значение из рамочной таблицы freqtrade: `│ <key> │ <value> │`."""
    m = re.search(rf"│\s*{re.escape(key)}\s*│\s*([^│]+?)\s*│", text)
    if not m:
        return None
    raw = m.group(1).replace("USDT", "").replace("%", "").strip().split()[0]
    try:
        return float(raw)
    except ValueError:
        return None


def parse_runs(run_dir: Path) -> pd.DataFrame:
    """Годовые метрики стенда из txt-логов батча m2v0."""
    rows = []
    for f in sorted(run_dir.glob("v0_*_*.txt")):
        m = re.match(r"v0_([a-z0-9]+)_(\d{4})\.txt$", f.name)
        if not m:
            continue
        t = f.read_text(errors="ignore")
        if "Profit factor" not in t:
            continue
        rows.append({"pair": PAIR_OF.get(m.group(1), m.group(1).upper()),
                     "year": int(m.group(2)),
                     "n": val(t, "Total/Daily Avg Trades"),
                     "usdt": val(t, "Absolute profit"),
                     "pf": val(t, "Profit factor"),
                     "wr": val(t, "Win / Draw / Loss")})
    return pd.DataFrame(rows)


def parse_map(path: Path) -> pd.DataFrame:
    """Карта §0 (режим «вход на каждом кресте»): ячейки `usdt/PF/N`."""
    raw = pd.read_csv(path)
    rows = []
    for _, rec in raw.iterrows():
        for y in ("2021", "2022", "2023", "2024", "2025", "2026"):
            cell = str(rec.get(y, "")).strip()
            if not cell or cell in ("—", "nan"):
                continue
            u, p, n = cell.split("/")
            rows.append({"pair": rec["pair"], "year": int(y), "n_map": int(n),
                         "usdt_map": int(float(u)), "pf_map": float(p)})
    return pd.DataFrame(rows)


def main() -> None:
    ap = argparse.ArgumentParser(description="Сводка по 20 парам списка §0 на стенде")
    ap.add_argument("--runs", default="/freqtrade/runs/m2v0/m2h")
    ap.add_argument("--map", dest="map_csv",
                    default="/freqtrade/analytics/runs/edge_sl/top20_2h_usdt_s100x3.csv")
    ap.add_argument("--out", default="/freqtrade/analytics/runs/m2h/v0_report")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)

    st = parse_runs(Path(args.runs))
    if st.empty:
        print("нет готовых прогонов")
        return
    mp = parse_map(Path(args.map_csv))
    cells = st.merge(mp, on=["pair", "year"], how="left")
    cells.to_csv(out / "v0_cells.csv", index=False)

    is_ = cells[cells.year.isin(IS_YEARS)]
    agg = (is_.groupby("pair")
           .agg(years=("year", "nunique"), n_is=("n", "sum"), n_min=("n", "min"),
                usdt_is=("usdt", "sum"), pf_min=("pf", "min"), pf_med=("pf", "median"),
                usdt_map_is=("usdt_map", "sum"))
           .reset_index())
    agg["n_per_year"] = (agg.n_is / agg.years).round(0)
    extra = (cells[cells.year.isin((2021, 2026))]
             .pivot_table(index="pair", columns="year", values="usdt", aggfunc="sum")
             .rename(columns={2021: "usdt_2021", 2026: "usdt_2026"}).reset_index())
    agg = agg.merge(extra, on="pair", how="left")
    agg["версия"] = agg.pair.map(VERSION)
    agg["perm_p"] = agg.pair.map(PERM_P)
    agg["pf>=1 все годы IS"] = agg.pf_min >= 1.0
    agg = agg.sort_values("usdt_is", ascending=False)
    agg.to_csv(out / "v0_summary.csv", index=False)

    cols = ["pair", "версия", "n_per_year", "usdt_is", "pf_min", "pf_med",
            "usdt_map_is", "usdt_2021", "usdt_2026", "perm_p"]
    print(f"=== СПИСОК ЗАДАНИЯ (§0) НА СТЕНДЕ: {len(agg)} пар, годы IS 2022–2025 ===")
    print(agg[cols].to_string(index=False))
    print(f"\nприбыльных по Σ IS: {int((agg.usdt_is > 0).sum())}/{len(agg)}; "
          f"PF ≥ 1 во все 4 года IS: {int((agg.pf_min >= 1).sum())}; "
          f"PF ≥ 1.5 во все годы (гейт фабрики): {int((agg.pf_min >= 1.5).sum())}; "
          f"мощность ≥ 75/год: {int((agg.n_per_year >= 75).sum())}")
    print("\n=== по годам (все ячейки) ===")
    piv = cells.pivot_table(index="pair", columns="year", values="usdt", aggfunc="sum")
    print(piv.round(0).to_string())
    print(f"\nCSV: {out}")


if __name__ == "__main__":
    main()
