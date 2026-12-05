"""
Grid 1h, часть 7, цикл 3 (§2.4): строки обучения модели в боте против исследования — из лога бэктеста GridRangePooled-образца (`GRID-ML <пара>: событий N … строк обучения M`)
и сетапов out/e_lab/<car-train> (с --from до --to) по парам; печать пар с расхождением и разности по годам (по --car-train и событиям --car-ev, если указан --events с ml_out).
    bash runs/grid_1h4h_p7/run_py2.sh analytics/runs/grid_range/ge_ftml_rows.py --log runs/grid_1h4h_p7/bt/ge_M4b.txt --car-train f1anw --car-ev f1a
"""
from __future__ import annotations

import argparse
import os
import re
import sys

import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ge_pool as gp  # noqa: E402


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--log", required=True)
    ap.add_argument("--car-train", default="f1anw")
    ap.add_argument("--car-ev", default="f1a")
    ap.add_argument("--from", dest="t0", default="2021-01-01")
    ap.add_argument("--to", default="2026-10-13")
    a = ap.parse_args()
    pat = re.compile(r"GRID-ML (\S+): событий (\d+) .*строк обучения (\d+)")
    bot = {}
    for line in open(os.path.join("/home/dev/trade", a.log), encoding="utf-8", errors="ignore"):
        m = pat.search(line)
        if m:
            bot[m.group(1)] = (int(m.group(2)), int(m.group(3)))
    t0, t1 = pd.Timestamp(a.t0, tz="UTC"), pd.Timestamp(a.to, tz="UTC")
    rows = []
    for p, (ne, nt) in sorted(bot.items()):
        out = {"pair": p, "bot_ev": ne, "bot_tr": nt}
        for car, k in ((a.car_ev, "lab_ev"), (a.car_train, "lab_tr")):
            lab = pd.read_feather(os.path.join(gp.BASE, "out", "e_lab", car, f"{p}.feather"), columns=["date", "setup"])
            lab["date"] = pd.to_datetime(lab["date"], utc=True)
            s = lab[(lab["setup"] != 0) & (lab["date"] < t1)]
            out[k] = int(len(s)) if k == "lab_ev" else int((s["date"] >= t0).sum())
            out[k + "_min"] = str(s["date"].min())[:10]
        rows.append(out)
    d = pd.DataFrame(rows)
    d["d_ev"] = d["bot_ev"] - d["lab_ev"]
    d["d_tr"] = d["bot_tr"] - d["lab_tr"]
    print(d.to_string(index=False))
    print("Σ", d[["bot_ev", "lab_ev", "bot_tr", "lab_tr"]].sum().to_dict())
    print("ROWS_OK")


if __name__ == "__main__":
    main()
