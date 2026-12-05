"""
Grid 1h, часть 7, цикл 3 (§2.4): диагностика расхождений «модель в боте ↔ дамп стенда» (ge_botml_check BOTML_WF_DIFF) — строки обучения, которые различаются: сетапы, где метка
extw12 бота ≠ метке out/e_lab/<car> (в т. ч. NaN у одной стороны: у стенда метка NaN, если сделка метки не построена — `gs.simulate` вернул None), и сетапы с неконечными признаками
набора в кэше / out/e_feat. Печать: пара, дата, сторона, метки, причина стенда (reason / dur_h из e_lab).
    bash runs/grid_1h4h_p7/run_py2.sh analytics/runs/grid_range/ge_botml_diag.py --set R15x --head extw12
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
import ge_botml as gb  # noqa: E402
import ge_botml_check as gc  # noqa: E402
import ge_pool as gp  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--car", default="f1a")
    ap.add_argument("--set", default="R15x")
    ap.add_argument("--head", default="extw12")
    ap.add_argument("--from", dest="t_from", default="2020-09-23")
    a = ap.parse_args()
    fs = [f for f in json.load(open(os.path.join(gp.BASE, "out", "e_2", "sets_f1a.json")))[a.set][a.head] if f != "side"]
    cf = [f for f in fs if not f.startswith(gb.NEW_PREFIX)]
    nf = [f for f in fs if f.startswith(gb.NEW_PREFIX)]
    tf_ = pd.Timestamp(a.t_from, tz="UTC")
    for p in sorted(x[:-8] for x in os.listdir(os.path.join(gp.BASE, "out", "e_lab", a.car)) if x.endswith(".feather")):
        df = gc.candles(p, tf_)
        lab = pd.read_feather(os.path.join(gp.BASE, "out", "e_lab", a.car, f"{p}.feather"), columns=["date", "setup", f"y_{a.head}", "reason", "dur_h"])
        lab["date"] = pd.to_datetime(lab["date"], utc=True)
        lab = lab.set_index("date").reindex(df.index)
        su = lab["setup"].fillna(0).to_numpy().astype(np.int8)
        rows = np.flatnonzero(su != 0)
        yb = gb.LABELS[a.head](df["high"].to_numpy(dtype=float), df["low"].to_numpy(dtype=float), rows, su[rows])
        yl = lab[f"y_{a.head}"].to_numpy(dtype=float)[rows]
        bad = (np.isfinite(yl) != np.isfinite(yb)) | (np.isfinite(yl) & np.isfinite(yb) & (yl != yb))
        for k in np.flatnonzero(bad):
            i = rows[k]
            print(f"LABEL {p} {df.index[i]} side {su[i]} стенд {yl[k]} бот {yb[k]} reason '{lab['reason'].iloc[i]}' dur {lab['dur_h'].iloc[i]} (баров до конца кадра {len(df) - 1 - i})")
        c = pd.read_feather(os.path.join(gp.CACHE, f"{p}.feather"), columns=["date"] + cf)
        c["date"] = pd.to_datetime(c["date"], utc=True)
        ref = c.set_index("date").reindex(df.index[rows])
        if nf:
            fe = pd.read_feather(os.path.join(gp.FEAT, f"{p}.feather"), columns=["date"] + nf)
            fe["date"] = pd.to_datetime(fe["date"], utc=True)
            ref = ref.join(fe.set_index("date").reindex(df.index[rows]))
        nn = ~np.isfinite(ref[fs].to_numpy(dtype=float)).all(axis=1)
        for k in np.flatnonzero(nn):
            print(f"FEATNAN {p} {df.index[rows[k]]} кэш NaN: {[f for f in fs if not np.isfinite(float(ref[f].iloc[k]))]}")
    print("DIAG_OK")


if __name__ == "__main__":
    main()
