"""
Grid-Range m4 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §12.2): контроль A3 и плацебо A4 из назначений плеча A1.
По узлу: сделки единого прогона A1 (`backtest_results/grid/m4_n<№>_A1.zip`, колонка leverage) + строки LEV лога движка (пара, время входа → сигнальный бар).
  * A3 — медиана назначенных плеч A1 по сделкам → `out/m4/lev_assign.json` {"<№>": {"median": …, "n": …, "hist": {L: N}}};
  * A4 — плечи A1 перемешаны между сделками узла (сиды 42 / 44) → `out/m4/lev_n<№>_s<сид>.csv` (pair, sig, lev): та же гистограмма без связи с ATR.
    bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m4_mklev.py --nums 1 6 9
"""
from __future__ import annotations

import argparse
import json
import os
import sys
from typing import Dict

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_m3_common import load_ft  # noqa: E402

OUT = "/home/dev/trade/analytics/runs/grid_range/out"
BT = "/home/dev/trade/backtest_results/grid"
BT_LOG = "/home/dev/trade/runs_bt"


def lev_log(tag: str) -> pd.DataFrame:
    """Строки LEV лога движка: pair, time (вход), sig (сигнальный бар), lev, flag."""
    rows = []
    for line in open(os.path.join(BT_LOG, f"{tag}.txt"), errors="ignore"):
        k = line.find("LEV|")
        if k < 0:
            continue
        p = line[k:].strip().split("|")
        rows.append({"pair": p[1], "time": p[2], "sig": p[3], "lev": float(p[8]), "flag": p[10]})
    return pd.DataFrame(rows).drop_duplicates(["pair", "time"], keep="last")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nums", nargs="+", type=int, default=[1, 6, 9])
    ap.add_argument("--seeds", nargs="+", type=int, default=[42, 44])
    a = ap.parse_args()
    os.makedirs(os.path.join(OUT, "m4"), exist_ok=True)
    jp = os.path.join(OUT, "m4", "lev_assign.json")
    res: Dict = json.load(open(jp)) if os.path.exists(jp) else {}
    for n in a.nums:
        tag = f"m4_n{n:02d}_A1"
        tr, _ = load_ft(os.path.join(BT, f"{tag}.zip"))
        lg = lev_log(tag)
        tr["time"] = [t.isoformat() for t in tr["open"]]
        m = tr.merge(lg[["pair", "time", "sig"]], on=["pair", "time"], how="left")
        miss = int(m["sig"].isna().sum())
        if miss:
            raise SystemExit(f"№ {n}: {miss} сделок без строки LEV")
        levs = m["leverage"].astype(float).to_numpy()
        med = float(np.median(levs))
        hist = {str(int(k)) if float(k).is_integer() else str(k): int(v) for k, v in pd.Series(levs).value_counts().sort_index().items()}
        res[str(n)] = {"median": med, "n": len(levs), "hist": hist, "mean": float(levs.mean())}
        print(f"№ {n}: сделок {len(levs)}, медиана плеча A1 {med}, среднее {levs.mean():.2f}, гистограмма {hist}")
        for s in a.seeds:
            perm = np.random.default_rng(s).permutation(levs)
            out = pd.DataFrame({"pair": m["pair"], "sig": m["sig"], "lev": perm})
            fp = os.path.join(OUT, "m4", f"lev_n{n:02d}_s{s}.csv")
            out.to_csv(fp, index=False)
            same = float((perm == levs).mean())
            corr = float(np.corrcoef(perm, levs)[0, 1]) if levs.std() > 0 else float("nan")
            print(f"   сид {s}: {fp} — доля совпавших плеч {same:.2f}, корреляция с A1 {corr:+.3f}")
    json.dump(res, open(jp, "w"), ensure_ascii=False, indent=1)
    print("MKLEV_OK")


if __name__ == "__main__":
    main()
