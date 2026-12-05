#!/usr/bin/env python3
"""
x1: разбор расхождения стенда с анализом фильтров P1 по ext6 (журнал §6 «анализ фильтров»): признаки H12 (HL / LH) и H6
(коррекция 0.3–0.8) в `p1_filters.build` считались по ОКОНЧАТЕЛЬНОЙ цене пивота A (`p0` ног P1), которая у `ext_O` после входа
может углубиться (правило чередования `pivots_ext`), т. е. через будущее. Здесь — те же фильтры на тех же ногах (исход `net`,
средний по годам) в двух версиях: по окончательной цене A (как P1) и по причинной (A = первое подтверждение, бар c − O).

Запуск (ВПС2): python3 analytics/runs/extrema/x1_leak_check.py --data <dir> --feat runs/extrema/p1f/legs_feat.parquet --out runs/extrema/stand/x1
"""
from __future__ import annotations

import argparse
import sys
from pathlib import Path

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.ici.ici_events import load_pair  # noqa: E402

O = 6
YEARS = (2022, 2023, 2024, 2025, 2026)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--feat", required=True)
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    d = pd.read_parquet(a.feat)
    d = d[d["det"] == "ext6"].copy()
    parts = []
    for pair, g in d.groupby("pair"):
        df = load_pair(Path(a.data), pair, "2h")
        lo, hi = df["low"].to_numpy(float), df["high"].to_numpy(float)
        g = g.sort_values("leg").copy()
        b = g["c"].to_numpy(int) - O
        g["a_causal"] = np.where(g["s"].to_numpy() > 0, lo[b], hi[b])
        p0 = g["p0"].to_numpy(float)
        prev = np.concatenate([[np.nan], p0[:-1]])            # P_{i−1}: к бару c окончателен
        prev2 = np.concatenate([[np.nan, np.nan], p0[:-2]])   # P_{i−2}: окончателен
        s = g["s"].to_numpy(float)
        g["hl_final"] = s * (p0 - prev2)
        g["hl_causal"] = s * (g["a_causal"].to_numpy() - prev2)
        g["corr_final"] = np.abs(p0 - prev) / np.abs(prev - prev2)
        g["corr_causal"] = np.abs(g["a_causal"].to_numpy() - prev) / np.abs(prev - prev2)
        parts.append(g)
    d = pd.concat(parts, ignore_index=True)
    md = ["# x1: HL и коррекция у ext6 — окончательная цена A (как P1) против причинной (первое подтверждение)\n",
          f"Ног ext6: {len(d)}; углубились после входа (idx0 > c): {int((d['idx0'] > d['c']).sum())}; "
          f"признак hl сменил знак: {int((np.sign(d['hl_final']) != np.sign(d['hl_causal'])).sum())}.\n",
          "Ячейка: N · средний `net` (ATR) отобранных; «все» — средний всех ног стороны.\n",
          "| сторона | фильтр | версия | " + " | ".join(str(y) for y in YEARS) + " |",
          "|---|---|---|" + "---|" * len(YEARS)]
    for sv, side in ((1, "лонг"), (-1, "шорт")):
        g = d[d["s"] == sv]
        cells = [f"{int((g['year'] == y).sum())} · {g.loc[g['year'] == y, 'net'].mean():+.3f}" for y in YEARS]
        md.append(f"| {side} | все | — | " + " | ".join(cells) + " |")
        for name, col, cond in (("HL / LH (hl > 0)", "hl", lambda x: x > 0), ("LL / HH (hl < 0)", "hl", lambda x: x < 0),
                                ("коррекция 0.3–0.8", "corr", lambda x: (x >= 0.3) & (x <= 0.8))):
            for ver in ("final", "causal"):
                m = cond(g[f"{col}_{ver}"].to_numpy(float))
                cells = []
                for y in YEARS:
                    sel = m & (g["year"].to_numpy() == y)
                    cells.append(f"{int(sel.sum())} · {g['net'].to_numpy()[sel].mean():+.3f}" if sel.any() else "—")
                md.append(f"| {side} | {name} | {'окончательная (P1)' if ver == 'final' else 'причинная'} | " + " | ".join(cells) + " |")
    txt = "\n".join(md)
    Path(a.out, "leak_check_ext6.md").write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
