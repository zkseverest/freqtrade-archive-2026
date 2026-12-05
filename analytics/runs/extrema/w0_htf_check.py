#!/usr/bin/env python3
"""
Extrema_Swing цикл 4, w0 (бриф `agent/factory/briefs/Extrema_Swing_v4_2026-10.md` §3 w0 п. 2): совпадают ли бары файла
`*-4h-futures.feather` с ресэмплом 2h той же пары по закрытым барам (OHLC бит-в-бит, объём). Стенд на ТФ входа 4h берёт средние 4h и
дневной ATR из ресэмпла 2h (`z_stand.HTF_SRC_TF`), движок freqtrade `ExtremaSwingZ4h` — из баров 4h самого ряда; при расхождении
средние 4h при входе 4h и входе 2h будут разными — это нужно знать до сравнения ТФ.

По каждой паре: число баров файла / ресэмпла, бары только в одном из рядов (в общем диапазоне дат), несовпадения OHLC (точное
равенство), макс. относительная разница объёма; EMA50 / 100 / 200 4h и дневной ATR14 (как `extrema_core._htf` / `z_context`) из обоих
источников на барах 4h с 2022 года — макс. относительная разница.

    python3 analytics/runs/extrema/w0_htf_check.py --data runs/grid_m7/data/binance/futures --out runs/extrema/z/w0
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.ici.ici_events import PAIRS36, load_pair  # noqa: E402
from analytics.signals import extrema_core as xc  # noqa: E402
from analytics.signals import mr_core as mc  # noqa: E402


def _maxrel(a: np.ndarray, b: np.ndarray) -> float:
    """Макс. |a − b| / |b| по барам, где оба конечны (NaN-маска должна совпадать — иначе inf)."""
    fa, fb = np.isfinite(a), np.isfinite(b)
    if not np.array_equal(fa, fb):
        return float("inf")
    if not fa.any():
        return 0.0
    with np.errstate(divide="ignore", invalid="ignore"):
        return float(np.nanmax(np.abs(a[fa] - b[fb]) / np.abs(b[fb])))


def check_pair(data_dir: Path, pair: str) -> Dict:
    f4 = load_pair(data_dir, pair, "4h")
    s2 = load_pair(data_dir, pair, "2h")
    r4 = xc.htf_bars(s2, "4h")
    r4["volume"] = s2["volume"].resample("4h").sum().reindex(r4.index)
    lo, hi = max(f4.index[0], r4.index[0]), min(f4.index[-1], r4.index[-1])
    fa, ra = f4[(f4.index >= lo) & (f4.index <= hi)], r4[(r4.index >= lo) & (r4.index <= hi)]
    common = fa.index.intersection(ra.index)
    a, b = fa.loc[common], ra.loc[common]
    ohlc_bad = ~((a[["open", "high", "low", "close"]].to_numpy() == b[["open", "high", "low", "close"]].to_numpy()).all(1))
    with np.errstate(divide="ignore", invalid="ignore"):
        vrel = np.abs(a["volume"].to_numpy() - b["volume"].to_numpy()) / np.maximum(np.abs(b["volume"].to_numpy()), 1e-12)
    out: Dict = {"n_file": int(len(f4)), "n_resample": int(len(r4)), "first_file": str(f4.index[0]), "first_resample": str(r4.index[0]),
                 "last_file": str(f4.index[-1]), "last_resample": str(r4.index[-1]),
                 "only_file": int(len(fa.index.difference(ra.index))), "only_resample": int(len(ra.index.difference(fa.index))),
                 "ohlc_mismatch": int(ohlc_bad.sum()), "ohlc_mismatch_dates": [str(x) for x in common[ohlc_bad][:5]],
                 "vol_maxrel": float(np.nanmax(vrel)) if len(vrel) else 0.0,
                 "vol_mismatch_gt_1e-9": int((vrel > 1e-9).sum())}
    # средние 4h и дневной ATR на барах 4h: источник — 4h-файл (движок) против ресэмпла 2h (стенд)
    zc_f = xc.z_context(f4, "4h", None, None)
    zc_s = xc.z_context(f4, "4h", None, s2)
    m22 = f4.index >= pd.Timestamp("2022-01-01", tz="UTC")
    for per in (50, 100, 200):
        out[f"ema{per}_4h_maxrel_2022"] = _maxrel(xc._htf(zc_f, "4h", f"e{per}")[m22], xc._htf(zc_s, "4h", f"e{per}")[m22])
    out["atr_d_maxrel_2022"] = _maxrel(zc_f["atr_d"][m22], zc_s["atr_d"][m22])
    # на барах 2h: стенд 2h берёт средние 4h из ресэмпла самого 2h-ряда — совпадают ли они со средней по 4h-файлу
    e200_2h = xc._htf(xc.z_context(s2, "2h", None, None), "4h", "e200")
    e200_from_file = xc.htf_project(mc.ema(f4["close"], 200), s2.index)
    m22b = s2.index >= pd.Timestamp("2022-01-01", tz="UTC")
    out["ema200_4h_on_2h_bars_file_vs_resample_maxrel_2022"] = _maxrel(e200_from_file[m22b], e200_2h[m22b])
    return out


def main() -> None:
    ap = argparse.ArgumentParser(description="w0: бары 4h-файла против ресэмпла 2h")
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--pairs", default="")
    a = ap.parse_args()
    data_dir, out = Path(a.data), Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    pairs = a.pairs.split(",") if a.pairs else PAIRS36
    rep = {p: check_pair(data_dir, p) for p in pairs}
    keys = ("only_file", "only_resample", "ohlc_mismatch", "vol_mismatch_gt_1e-9")
    tot = {k: int(sum(r[k] for r in rep.values())) for k in keys}
    worst = {k: float(max(r[k] for r in rep.values())) for k in
             ("vol_maxrel", "ema50_4h_maxrel_2022", "ema100_4h_maxrel_2022", "ema200_4h_maxrel_2022", "atr_d_maxrel_2022",
              "ema200_4h_on_2h_bars_file_vs_resample_maxrel_2022")}
    summ = {"pairs": len(rep), "totals": tot, "worst": worst,
            "ohlc_identical_all": tot["ohlc_mismatch"] == 0 and tot["only_file"] == 0 and tot["only_resample"] == 0}
    (out / "htf_check.json").write_text(json.dumps({"summary": summ, "pairs": rep}, ensure_ascii=False, indent=1), encoding="utf-8")
    md = ["# w0: бары 4h-файла против ресэмпла 2h (36 пар)\n", f"Итог: {json.dumps(summ, ensure_ascii=False)}\n",
          "| пара | баров файл / ресэмпл | только файл / только ресэмпл | OHLC ≠ | объём ≠ (> 1e-9) · макс. отн. | EMA200 4h · EMA100 · EMA50 макс. отн. с 2022 | ATR_d макс. отн. | первый бар файл / ресэмпл |",
          "|---|---|---|---|---|---|---|---|"]
    for p, r in rep.items():
        md.append(f"| {p} | {r['n_file']} / {r['n_resample']} | {r['only_file']} / {r['only_resample']} | {r['ohlc_mismatch']} | "
                  f"{r['vol_mismatch_gt_1e-9']} · {r['vol_maxrel']:.2e} | {r['ema200_4h_maxrel_2022']:.1e} · {r['ema100_4h_maxrel_2022']:.1e} · "
                  f"{r['ema50_4h_maxrel_2022']:.1e} | {r['atr_d_maxrel_2022']:.1e} | {r['first_file'][:16]} / {r['first_resample'][:16]} |")
    (out / "htf_check.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print(json.dumps(summ, ensure_ascii=False))
    (out / "htf_check.done").write_text("ok", encoding="utf-8")


if __name__ == "__main__":
    main()
