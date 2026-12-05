"""
Grid 1h, часть 7, цикл 3 (§2.4): диагностика FTML_DIFF — где прогноз модели в боте (события GridRangeP5ML, grid.ml_out) расходится с дампом стенда: доля совпадений по годам / кварталам
событий; совпадение множества событий бота с сетапами стенда (out/e_lab/<car>) по годам (лишние / недостающие) — признак расхождения строк обучения (сигналы движка на прогреве).
    bash runs/grid_1h4h_p7/run_py2.sh analytics/runs/grid_range/ge_ftml_diag.py --events runs/grid_1h4h_p7/bt/ge_M4b_ml.feather --dump e_rx_b200 --car f1a
"""
from __future__ import annotations

import argparse
import os
import sys

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ge_pool as gp  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--events", required=True)
    ap.add_argument("--dump", required=True)
    ap.add_argument("--car", default="f1a")
    ap.add_argument("--head", default="extw12")
    a = ap.parse_args()
    ev = pd.read_feather(os.path.join("/home/dev/trade", a.events))
    rows, setd = [], []
    for p, g in ev.groupby("pair"):
        d = pd.read_feather(os.path.join(gp.PRED, a.dump, f"{p}.feather"), columns=["date", f"&-{a.head}"])
        d["date"] = pd.to_datetime(d["date"], utc=True)
        t = pd.DatetimeIndex(g["t"].to_numpy(dtype=np.int64), tz="UTC")
        ref = d.set_index("date")[f"&-{a.head}"].reindex(t).to_numpy(dtype=float)
        rows.append(pd.DataFrame({"pair": p, "t": t, "bot": g[a.head].to_numpy(dtype=float), "ref": ref}))
        lab = pd.read_feather(os.path.join(gp.BASE, "out", "e_lab", a.car, f"{p}.feather"), columns=["date", "setup"])
        lab["date"] = pd.to_datetime(lab["date"], utc=True)
        s = set(lab.loc[(lab["setup"] != 0) & (lab["date"] >= pd.Timestamp("2021-07-01", tz="UTC")) & (lab["date"] < pd.Timestamp("2026-10-13", tz="UTC")), "date"])
        b = set(t[t < pd.Timestamp("2026-10-13", tz="UTC")])
        for x in s - b:
            setd.append((p, x, "только стенд"))
        for x in b - s:
            setd.append((p, x, "только бот"))
    c = pd.concat(rows, ignore_index=True)
    c["eq"] = np.abs(c["bot"] - c["ref"]) <= 1e-6
    c["q"] = c["t"].dt.year.astype(str) + "Q" + c["t"].dt.quarter.astype(str)
    print(c.groupby("q")["eq"].agg(["size", "mean"]).round(3).to_string())
    sd = pd.DataFrame(setd, columns=["pair", "t", "kind"])
    if len(sd):
        sd["y"] = pd.DatetimeIndex(sd["t"]).year
        print(sd.groupby(["y", "kind"]).size().to_string())
        print(sd.sort_values("t").head(20).to_string())
    else:
        print("события бота = сетапы стенда (2021-07 … 2026-10-13)")
    print("DIAG_OK")


if __name__ == "__main__":
    main()
