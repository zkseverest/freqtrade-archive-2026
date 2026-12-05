#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs — CSV-таблица батча → Markdown-приложение «пара × вариант × год» (полные числа, без агрегатов по панели).

Запуск (docker VPS-2): python _m2h_pairs_md.py --csv <таблица.csv> --title "Т1. Фаза 1 …" --cols tag,S_IS,… [--sort S_IS]
  --key-col — колонка-имя варианта (tag|cfg); вывод в stdout (директор дописывает в `MACross_2h_Pairs_Tables.md`).
"""
from __future__ import annotations

import argparse

import pandas as pd


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--csv", required=True)
    ap.add_argument("--title", required=True)
    ap.add_argument("--cols", required=True)
    ap.add_argument("--sort", default="S_IS")
    ap.add_argument("--filter", default="")
    a = ap.parse_args()
    T = pd.read_csv(a.csv)
    if a.filter:
        T = T.query(a.filter)
    cols = a.cols.split(",")
    print(f"\n## {a.title}\n")
    for pair, g in T.groupby("pair", sort=True):
        g = g.sort_values(a.sort, ascending=False)
        print(f"\n### {pair} ({len(g)})\n")
        print("| " + " | ".join(cols) + " |")
        print("|" + "---|" * len(cols))
        for _, r in g.iterrows():
            print("| " + " | ".join("" if pd.isna(r.get(c)) else str(r.get(c)) for c in cols) + " |")


if __name__ == "__main__":
    main()
