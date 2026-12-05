"""
Grid 1h / 2h / 4h, часть 3, блок F: «тихие» сутки для деления прогона freqtrade по времени (лимит позиций связывает пары — части по парам нельзя): по сделкам цепочки стенда
(trades_<имя>.feather `gv_pf.py`) — полуночи UTC, вокруг которых нет открытых позиций не меньше --pad ч с обеих сторон; ближайшие к целевым датам.
    python3 analytics/runs/grid_range/gv_quiet.py --trades out/v_7/trades_K0·G2·N10·Ltf·wl.feather --targets 2023-08-01 2025-03-01 --pad 12
"""
import argparse
import os

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--trades", required=True)
    ap.add_argument("--targets", nargs="+", required=True)
    ap.add_argument("--pad", type=int, default=12)
    a = ap.parse_args()
    t = pd.read_feather(os.path.join(BASE, a.trades))
    o = pd.to_datetime(t["open"], utc=True)
    c = o + pd.to_timedelta(t["dur_h"].astype(float) + 1, unit="h")
    days = pd.date_range("2022-02-01", "2026-09-30", freq="D", tz="UTC")
    pad = pd.Timedelta(hours=a.pad)
    ov = np.array([((o < d + pad) & (c > d - pad)).sum() for d in days])
    quiet = days[ov == 0]
    print(f"тихих полуночей (±{a.pad} ч без позиций): {len(quiet)} из {len(days)}")
    for tg in a.targets:
        T = pd.Timestamp(tg, tz="UTC")
        k = int(np.argmin(np.abs((quiet - T).total_seconds()))) if len(quiet) else -1
        print(f"  цель {tg}: ближайшая тихая {quiet[k].date() if k >= 0 else '—'}")


if __name__ == "__main__":
    main()
