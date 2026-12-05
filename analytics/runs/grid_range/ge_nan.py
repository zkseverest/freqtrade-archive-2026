"""
Grid 1h, часть 7 (диагностика покрытия дампа): доля сетапов с конечными признаками набора головы по годам и сторонам и признаки с пропусками (`ge_pool.load`).
    bash runs/grid_1h4h_p7/run_py.sh analytics/runs/grid_range/ge_nan.py --car f1a --sets out/e_2/sets_f1a.json --set P15 --head cont_p50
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
    ap.add_argument("--car", required=True)
    ap.add_argument("--sets", required=True)
    ap.add_argument("--set", required=True)
    ap.add_argument("--head", required=True)
    a = ap.parse_args()
    feats = json.load(open(os.path.join(gp.BASE, a.sets)))[a.set][a.head]
    pairs = [x[:-8] for x in sorted(os.listdir(os.path.join(gp.BASE, "out", "e_lab", a.car))) if x.endswith(".feather")]
    D = gp.load(a.car, feats, [a.head], pairs, [])
    X = np.concatenate([b["X"] for b in D["blocks"]])
    T = pd.DatetimeIndex(np.concatenate([b["T"] for b in D["blocks"]]), tz="UTC")
    side = np.concatenate([b["side"] for b in D["blocks"]])
    pr = np.concatenate([[b["pair"]] * len(b["T"]) for b in D["blocks"]])
    fin = np.isfinite(X).all(axis=1)
    for y in range(2021, 2027):
        m = T.year == y
        print(f"{y}: сетапов {int(m.sum())}, все признаки конечны {int((fin & m).sum())} ({100 * (fin & m).sum() / max(m.sum(), 1):.0f} %)")
    for k, f in enumerate(feats):
        nn = ~np.isfinite(X[:, k])
        if nn.any():
            yy = pd.Series(T.year[nn]).value_counts().sort_index().to_dict()
            pp = pd.Series(pr[nn]).value_counts().head(5).to_dict()
            print(f"  {f}: пропусков {int(nn.sum())}; по годам {yy}; пары {pp}")
    from analytics.signals import mr_pool
    y = np.concatenate([b["Y"][a.head] for b in D["blocks"]])
    Tn = np.concatenate([b["T"] for b in D["blocks"]])
    ok = fin & np.isfinite(y)
    print(f"меток конечно: {int(np.isfinite(y).sum())} из {len(y)}; по годам {pd.Series(T.year[np.isfinite(y)]).value_counts().sort_index().to_dict()}")
    for s in mr_pool.window_starts("2021-07-01", pd.Timestamp("2024-03-01", tz="UTC"), 30):
        sn = s.value
        n = int((ok & (Tn >= sn - 365 * mr_pool.DAY_NS) & (Tn < sn - gp.PURGE_BARS * 3600 * 10 ** 9)).sum())
        print(f"  окно {s.date()}: строк {n}{' — нет модели' if n < mr_pool.MIN_TRAIN_ROWS else ''}")
    print("NAN_OK")


if __name__ == "__main__":
    main()
