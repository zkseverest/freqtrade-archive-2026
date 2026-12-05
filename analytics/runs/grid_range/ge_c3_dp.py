"""
Grid 1h, часть 7, цикл 3 (бриф §2.7 п. 1, §2.4 — freqtrade с моделью в боте): нужна ли боту популяция m_dp кэша (все 276 признаков пула конечны) — доля сетапов F1а-фин
с m_dp = 0 по годам (с 2021-07-01, начало прогнозов) и доля сетапов с неконечными признаками набора головы (--set / --head).
    bash runs/grid_1h4h_p7/run_py2.sh analytics/runs/grid_range/ge_c3_dp.py --set R15x --head extw12
"""
from __future__ import annotations

import argparse
import json
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ge_pool as gp  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--car", default="f1a")
    ap.add_argument("--set", default="R15x")
    ap.add_argument("--head", default="extw12")
    a = ap.parse_args()
    fs = [f for f in json.load(open(os.path.join(gp.BASE, "out", "e_2", "sets_f1a.json")))[a.set][a.head] if f != "side"]
    cf = [f for f in fs if not f.startswith(("ix_", "ga_", "gk_8", "xr_"))]
    nf = [f for f in fs if f not in cf]
    t0 = pd.Timestamp("2021-07-01", tz="UTC")
    rows = []
    for p in sorted(x[:-8] for x in os.listdir(os.path.join(gp.BASE, "out", "e_lab", a.car)) if x.endswith(".feather")):
        lab = pd.read_feather(os.path.join(gp.BASE, "out", "e_lab", a.car, f"{p}.feather"), columns=["date", "setup"])
        lab["date"] = pd.to_datetime(lab["date"], utc=True)
        c = pd.read_feather(os.path.join(gp.CACHE, f"{p}.feather"), columns=["date", "m_dp"] + cf)
        c["date"] = pd.to_datetime(c["date"], utc=True)
        d = lab.merge(c, on="date", how="left")
        if nf:
            fe = pd.read_feather(os.path.join(gp.FEAT, f"{p}.feather"), columns=["date"] + nf)
            fe["date"] = pd.to_datetime(fe["date"], utc=True)
            d = d.merge(fe, on="date", how="left")
        d = d[(d["setup"] != 0) & (d["date"] >= t0)]
        fin = np.isfinite(d[fs].to_numpy(dtype=float)).all(axis=1)
        for y, g in d.groupby(d["date"].dt.year):
            m = fin[(d["date"].dt.year == y).to_numpy()]
            rows.append({"pair": p, "year": int(y), "n": len(g), "dp0": int((~g["m_dp"].fillna(False).astype(bool)).sum()), "feat_nan": int((~m).sum()),
                         "dp1_feat_nan": int(((g["m_dp"].fillna(False).astype(bool)).to_numpy() & ~m).sum())})
    df = pd.DataFrame(rows)
    print(df.groupby("year")[["n", "dp0", "feat_nan", "dp1_feat_nan"]].sum().to_string())
    print(df[df["dp0"] > 0].groupby("pair")[["n", "dp0"]].sum().to_string())
    print("DP_OK")


if __name__ == "__main__":
    main()
