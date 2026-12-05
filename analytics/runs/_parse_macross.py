"""
Разбор money-прогонов линии MACross — единый парсер для всех батчей.

ЗАЧЕМ. Батчи (F-1, E-1, серия полного креста) складывают текстовый вывод `freqtrade
backtesting` в `analytics/runs/macross_*/`. Этот скрипт извлекает метрики и сводит их в
таблицу «конфигурация × год», чтобы не переписывать регулярки в каждой сессии.

ЗАПУСК:
  cd /home/dev/trade
  python3 analytics/runs/_parse_macross.py --dir analytics/runs/macross_series
  python3 analytics/runs/_parse_macross.py --dir analytics/runs/macross_E1 --top 15
  python3 analytics/runs/_parse_macross.py --dir analytics/runs/macross_series --csv out.csv

Имя файла ожидается в формате `<конфиг>_<год>.txt`, где год — 4 цифры.
База для сравнения (голый крест) — `--base` с путём к прогонам `MACrossBaseline_4h`.
"""
from __future__ import annotations

import argparse
import re
from collections import defaultdict
from pathlib import Path

import pandas as pd

YEARS = ["2023", "2024", "2025", "2026"]

# строка STRATEGY SUMMARY: Strategy │ Trades │ AvgProfit% │ TotProfit │ TotProfit% │ Duration │ W D L Win% │ Drawdown
_SUMMARY = (r"{cls}\s*│\s*(\d+)\s*│\s*(-?[\d.]+)\s*│\s*(-?[\d.]+)\s*│\s*(-?[\d.]+)\s*│"
            r"\s*([^│]+?)\s*│\s*(\d+)\s+(\d+)\s+(\d+)\s+([\d.]+)\s*│\s*([\d.]+) USDT\s+([\d.]+)%")


def _find(text: str, pattern: str, default: str = "") -> str:
    m = re.search(pattern, text)
    return m.group(1).strip() if m else default


def parse_run(path: Path, cls: str = "MACrossFreqAI_4h") -> dict | None:
    """Метрики одного прогона. None, если прогон не завершился."""
    try:
        t = path.read_text()
    except OSError:
        return None
    i = t.find("STRATEGY SUMMARY")
    m = re.search(_SUMMARY.format(cls=cls), t[i:] if i > 0 else t)
    if not m:
        return None
    return {
        "n": int(m.group(1)),
        "avg_pct": float(m.group(2)),
        "usdt": float(m.group(3)),
        "wr": float(m.group(9)),
        "dd_usdt": float(m.group(10)),
        "dd_pct": float(m.group(11)),
        "pf": float(_find(t, r"Profit factor\s+│\s+([\d.]+)", "0")),
        "sharpe": float(_find(t, r"Sharpe \(closed trades\)\s+│\s+(-?[\d.]+)", "0")),
        "long_short": _find(t, r"Long / Short profit USDT\s+│\s+(\S+ / \S+)", "—"),
    }


def collect(run_dir: Path, cls: str = "MACrossFreqAI_4h") -> pd.DataFrame:
    """Все прогоны каталога → длинная таблица (конфиг, год, метрики)."""
    rows = []
    for f in sorted(run_dir.glob("*.txt")):
        m = re.match(r"^(.*)_(\d{4})$", f.stem)
        if not m:
            continue
        cfg, year = m.group(1), m.group(2)
        r = parse_run(f, cls)
        if r is None:
            rows.append({"config": cfg, "year": year, "status": "FAIL"})
            continue
        rows.append({"config": cfg, "year": year, "status": "OK", **r})
    return pd.DataFrame(rows)


def summarize(df: pd.DataFrame) -> pd.DataFrame:
    """Свод по конфигурации: сумма за все годы + число прибыльных лет."""
    ok = df[df["status"] == "OK"]
    g = ok.groupby("config").agg(
        years=("year", "count"),
        n=("n", "sum"),
        usdt=("usdt", "sum"),
        dd_max=("dd_pct", "max"),
        pf_min=("pf", "min"),
        pf_med=("pf", "median"),
    )
    g["per_year"] = g["usdt"] / g["years"]
    g["per_trade"] = g["usdt"] / g["n"].replace(0, pd.NA)
    g["years_pos"] = ok[ok["usdt"] > 0].groupby("config").size().reindex(g.index).fillna(0).astype(int)
    return g.sort_values("usdt", ascending=False)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--cls", default="MACrossFreqAI_4h")
    ap.add_argument("--top", type=int, default=25)
    ap.add_argument("--csv", default="")
    args = ap.parse_args()

    df = collect(Path(args.dir), args.cls)
    if df.empty:
        raise SystemExit(f"в {args.dir} не найдено файлов вида <конфиг>_<год>.txt")
    n_fail = int((df["status"] == "FAIL").sum())
    print(f"прогонов: {len(df)} · успешных: {len(df) - n_fail} · неудачных: {n_fail}")
    if n_fail:
        print("  не завершились:", ", ".join(df[df.status == 'FAIL'].config.head(10)))

    s = summarize(df)
    print(f"\nТОП-{args.top} конфигураций по деньгам за все годы:")
    print(f"{'конфигурация':44s}|{'лет':>4s}|{'N':>5s}|{'USDT':>9s}|{'/год':>8s}|"
          f"{'/сделку':>8s}|{'DDmax%':>7s}|{'PFмин':>6s}|{'лет+':>5s}")
    print("-" * 105)
    for cfg, r in s.head(args.top).iterrows():
        print(f"{cfg[:44]:44s}|{int(r['years']):>4d}|{int(r['n']):>5d}|{r['usdt']:>9.2f}|"
              f"{r['per_year']:>8.1f}|{r['per_trade']:>8.2f}|{r['dd_max']:>7.2f}|"
              f"{r['pf_min']:>6.2f}|{int(r['years_pos']):>3d}/4")

    if args.csv:
        df.to_csv(args.csv, index=False)
        s.to_csv(args.csv.replace(".csv", "_summary.csv"))
        print(f"\nсохранено: {args.csv} и {args.csv.replace('.csv', '_summary.csv')}")


if __name__ == "__main__":
    main()
