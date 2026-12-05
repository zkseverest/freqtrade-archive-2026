"""Сравнение старых и новых 2h-файлов (решение пользователя 23.10 п. 23а: перекачка 2h из-за обрезанного бара 2024-10-31 16:00 у 22 пар).

Запуск (ВПС2, контейнер stable_freqai, python3):
    python3 analytics/runs/extrema/compare_2h_data.py --old runs/grid_m7/data/binance/futures --new runs/grid_m7/data_new/futures --out runs/extrema/dl/compare_2h.md
Для каждой пары: число баров и диапазон дат старого и нового файла; бары, которых нет в одном из файлов; бары с расхождением OHLCV (любая колонка,
относительное отличие > 1e-9); список дат расхождений (до 12) и отдельно — бар 2024-10-31 16:00. Только факты, файлы не меняются.
"""
from __future__ import annotations

import argparse
from pathlib import Path
from typing import List

import numpy as np
import pandas as pd

COLS = ["open", "high", "low", "close", "volume"]
DEFECT = pd.Timestamp("2024-10-31 16:00:00")


def load(p: Path) -> pd.DataFrame:
    """Feather → DataFrame с наивным UTC-индексом по date."""
    df = pd.read_feather(p)
    df["date"] = pd.to_datetime(df["date"], utc=True).dt.tz_convert(None)
    return df.set_index("date").sort_index()


def main() -> None:
    """CLI."""
    ap = argparse.ArgumentParser()
    ap.add_argument("--old", required=True)
    ap.add_argument("--new", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--end", default="2026-09-29 22:00:00", help="последний бар старых файлов — сравнение до него включительно")
    a = ap.parse_args()
    old_dir, new_dir = Path(a.old), Path(a.new)
    end = pd.Timestamp(a.end)
    lines: List[str] = ["# Сравнение 2h-файлов: старые (data) против новых (data_new), до " + str(end), "",
                        "| пара | баров old / new (до end) | старт old / new | нет в new | нет в old | расхождений OHLCV | бар 2024-10-31 16:00 old → new (volume) | даты расхождений (≤ 12) |",
                        "|---|---|---|---|---|---|---|---|"]
    tot_diff, tot_missing = 0, 0
    for p_old in sorted(old_dir.glob("*-2h-futures.feather")):
        p_new = new_dir / p_old.name
        pair = p_old.name.split("_")[0]
        if not p_new.exists():
            lines.append(f"| {pair} | — | — | нет нового файла | | | | |")
            continue
        o, n = load(p_old), load(p_new)
        o, n = o[o.index <= end], n[n.index <= end]
        miss_new = o.index.difference(n.index)
        miss_old = n.index.difference(o.index)
        common = o.index.intersection(n.index)
        oc, nc = o.loc[common, COLS].to_numpy(float), n.loc[common, COLS].to_numpy(float)
        with np.errstate(invalid="ignore", divide="ignore"):
            rel = np.abs(oc - nc) / np.maximum(np.abs(oc), 1e-12)
        diff_rows = np.where((rel > 1e-9).any(axis=1))[0]
        dates = [str(common[i]) for i in diff_rows[:12]]
        dv = "—"
        if DEFECT in o.index and DEFECT in n.index:
            dv = f"{o.loc[DEFECT, 'volume']:.0f} → {n.loc[DEFECT, 'volume']:.0f}" + (" ≠" if DEFECT in [common[i] for i in diff_rows] else " =")
        tot_diff += len(diff_rows)
        tot_missing += len(miss_new) + len(miss_old)
        lines.append(f"| {pair} | {len(o)} / {len(n)} | {o.index[0].date()} / {n.index[0].date()} | {len(miss_new)} | {len(miss_old)} | {len(diff_rows)} | {dv} | "
                     + ("; ".join(dates) or "—") + " |")
    lines += ["", f"Итого: баров с расхождением OHLCV — {tot_diff}; баров, отсутствующих в одном из файлов, — {tot_missing}."]
    Path(a.out).write_text("\n".join(lines), encoding="utf-8")
    print("\n".join(lines))


if __name__ == "__main__":
    main()
