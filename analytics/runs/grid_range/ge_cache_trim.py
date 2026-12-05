"""
Grid 1h, часть 7, цикл 2 (диск ВПС2, рамка ≥ 6 ГБ): компактный кэш признаков 1h части 1 — в файлах пар cache_1h остаются date, m_dp, признаки пула (`pool_features_1h.json`
keep, 276), якоря скрина a_* и правила-якоря ref_* из --keep-refs; метки y_* частей 1–2 и маски носителей m_* (кроме m_dp) удаляются (цикл 2 строит метки сам, `ge_labels`).
Значения оставшихся колонок не меняются (контроль: сумма NaN и хэш одной колонки до / после).
    python analytics/runs/grid_range/ge_cache_trim.py --dir /home/dev/trade/runs/grid_1h4h/ml_ws/analytics/runs/grid_range/out/ml_h/1h
"""
from __future__ import annotations

import argparse
import json
import os

import numpy as np
import pandas as pd

REFS = ("ref_mae", "ref_volrank", "ref_hold", "ref_rg_k6b", "ref_dg_k6b")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--dir", required=True)
    ap.add_argument("--keep-refs", nargs="*", default=list(REFS))
    a = ap.parse_args()
    keep = list(json.load(open(os.path.join(a.dir, "pool_features_1h.json")))["keep"])
    cd = os.path.join(a.dir, "cache_1h")
    mb0 = mb1 = 0.0
    bad = 0
    for fn in sorted(x for x in os.listdir(cd) if x.endswith(".feather")):
        p = os.path.join(cd, fn)
        mb0 += os.path.getsize(p) / 1e6
        df = pd.read_feather(p)
        cols = ["date", "m_dp"] + [c for c in df.columns if c in set(keep)] + [c for c in df.columns if c.startswith("a_")] + [c for c in a.keep_refs if c in df.columns]
        cols = list(dict.fromkeys(cols))
        miss = [c for c in keep if c not in df.columns]
        out = df[cols]
        nan_ok = int(out.select_dtypes("number").isna().sum().sum()) == int(df[cols].select_dtypes("number").isna().sum().sum())
        h0 = pd.util.hash_pandas_object(df[keep[0]], index=False).sum()
        out.to_feather(p, compression="zstd")
        h1 = pd.util.hash_pandas_object(pd.read_feather(p, columns=[keep[0]])[keep[0]], index=False).sum()
        bad += int(not nan_ok or h0 != h1 or bool(miss))
        mb1 += os.path.getsize(p) / 1e6
        print(f"  {fn}: {df.shape[1]} → {len(cols)} колонок, без признаков пула {len(miss)}", flush=True)
    print(f"TRIM {'OK' if bad == 0 else 'CHECK'}: {mb0:.0f} → {mb1:.0f} МБ; расхождений {bad}")


if __name__ == "__main__":
    main()
