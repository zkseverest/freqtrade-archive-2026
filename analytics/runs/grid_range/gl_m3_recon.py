"""
Grid-Range m3 (бриф §10.0 / §10.2): сверка портфельной оси стенда (slip 0, `gl_m3_pf.py --export`) с единым прогоном freqtrade 36 пар одним ботом.

    bash runs/run_py_ml.sh analytics/runs/grid_range/gl_m3_recon.py --stand m3_pf_s0 --pairs-spec "1:base:<zip>" "1:L10:<zip>" …

По паре (узел, вариант): N, Σ (вход в [2022-01-01, 2026-09-26)), ΔN, ΔΣ, совпадение по (пара, сторона, бар входа), доля одинаковых стоп-исходов. Приёмка: ΔN ≤ 3 %, ΔΣ ≤ 5 %.
Выход: out/m3/recon_ft36.md → RECON36_OK / RECON36_FAIL.
"""
from __future__ import annotations

import argparse
import os
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_m3_common import load_ft  # noqa: E402

OUT = "/home/dev/trade/analytics/runs/grid_range/out"
T0 = pd.Timestamp("2022-01-01", tz="UTC")
T1 = pd.Timestamp("2026-09-26", tz="UTC")
NAMES = {"base": "опорный", "L10": "П2 лимит 10", "L15": "П2 лимит 15", "L20": "П2 лимит 20", "P24e": "П3 пауза 24 ч, входы", "P48e": "П3 пауза 48 ч, входы",
         "P24a": "П3 пауза 24 ч, входы + докупки", "P48a": "П3 пауза 48 ч, входы + докупки"}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stand", default="m3_pf_s0")
    ap.add_argument("--pairs-spec", nargs="+", required=True, help="<№>:<вариант>:<zip freqtrade>")
    a = ap.parse_args()
    L = ["| № | вариант | стенд N / Σ | freqtrade N / Σ | ΔN | ΔΣ | совпало (пара, сторона, вход) | стоп-исход совпал | ✓ |", "|---|---|---|---|---:|---:|---:|---:|---|"]
    ok_all = True
    for spec in a.pairs_spec:
        num, var, zp = spec.split(":", 2)
        st = pd.read_feather(os.path.join(OUT, "m3", a.stand, f"trades_{var}.feather"))
        st = st[(st["node"] == int(num))]
        st["open"] = pd.to_datetime(st["open"], utc=True)
        st = st[(st["open"] >= T0) & (st["open"] < T1)]
        ft, _ = load_ft(zp)
        ft = ft[(ft["open"] >= T0) & (ft["open"] < T1)]
        ks = pd.MultiIndex.from_arrays([st["pair"], st["side"].astype(int), st["open"]])
        kf = pd.MultiIndex.from_arrays([ft["pb"], ft["side"].astype(int), ft["open"]])
        common = ks.intersection(kf)
        rs = pd.Series(st["stop"].values, index=ks)
        rf = pd.Series(ft["is_stop"].values, index=kf)
        same_stop = float((rs.loc[common].values == rf.loc[common].values).mean()) if len(common) else float("nan")
        n_s, n_f = len(st), len(ft)
        s_s, s_f = float(st["pnl"].sum()), float(ft["profit_abs"].sum())
        dn, ds = (n_f - n_s) / n_s if n_s else float("nan"), (s_f - s_s) / abs(s_s) if s_s else float("nan")
        ok = abs(dn) <= 0.03 and abs(ds) <= 0.05
        ok_all &= ok
        L.append(f"| {num} | {NAMES.get(var, var)} | {n_s} / {s_s:+.0f} | {n_f} / {s_f:+.0f} | {dn:+.1%} | {ds:+.1%} | {len(common)} | {same_stop:.0%} | {'✓' if ok else '✗'} |")
    md = "\n".join(L)
    os.makedirs(os.path.join(OUT, "m3"), exist_ok=True)
    open(os.path.join(OUT, "m3", "recon_ft36.md"), "w").write(md + "\n")
    print(md)
    print("RECON36_OK" if ok_all else "RECON36_FAIL")


if __name__ == "__main__":
    main()
