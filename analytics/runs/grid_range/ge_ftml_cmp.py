"""
Grid 1h, часть 7, цикл 3 (бриф §2.4): сверка прогнозов модели В БОТЕ (события портфеля GridRangeP5ML, grid.ml_out) с дампом стенда (pred_h/<id>, &-<голова>) на тех же сигнальных
барах: совпадение прогноза до 1e-6, max |Δ|, NaN-расхождения; доля вето по сторонам и годам. Выход — markdown.
    bash runs/grid_1h4h_p7/run_py2.sh analytics/runs/grid_range/ge_ftml_cmp.py --events runs/grid_1h4h_p7/bt/ge_M4_ml.feather --dump e_rx_a200 --head extw12 --out out/e_32/ftml_M4.md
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
    ap.add_argument("--head", default="extw12")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    ev = pd.read_feather(a.events if a.events.startswith("/") else os.path.join("/home/dev/trade", a.events))
    rows = []
    for p, g in ev.groupby("pair"):
        d = pd.read_feather(os.path.join(gp.PRED, a.dump, f"{p}.feather"), columns=["date", f"&-{a.head}"])
        d["date"] = pd.to_datetime(d["date"], utc=True)
        ref = d.set_index("date")[f"&-{a.head}"].reindex(pd.DatetimeIndex(g["t"].to_numpy(dtype=np.int64), tz="UTC")).to_numpy(dtype=float)
        rows.append(pd.DataFrame({"pair": p, "t": g["t"].to_numpy(), "side": g["side"].to_numpy(), "bot": g[a.head].to_numpy(dtype=float), "ref": ref, "ok": g["ok"].to_numpy()}))
    c = pd.concat(rows, ignore_index=True)
    both = np.isfinite(c["bot"]) & np.isfinite(c["ref"])
    d = np.abs(c.loc[both, "bot"] - c.loc[both, "ref"])
    nanm = int((np.isfinite(c["bot"]) != np.isfinite(c["ref"])).sum())
    c["year"] = pd.DatetimeIndex(c["t"].to_numpy(dtype=np.int64), tz="UTC").year
    md = [f"# Модель в боте против дампа {a.dump} ({a.head}) — события портфеля {os.path.basename(a.events)}", "",
          f"Событий {len(c)}; с прогнозом у обоих {int(both.sum())}; совпадает до 1e-6 — {int((d <= 1e-6).sum())} ({100 * (d <= 1e-6).mean() if len(d) else 0:.2f} %); "
          f"max abs Δ {d.max() if len(d) else float('nan'):.2e}; расхождений NaN {nanm}.", "",
          "| год | лонг событий | вето лонг | шорт событий | вето шорт |", "|---|---:|---:|---:|---:|"]
    for y, g in c.groupby("year"):
        L, S = g[g["side"] == 1], g[g["side"] == -1]
        md.append(f"| {y} | {len(L)} | {int((~L['ok'].astype(bool)).sum())} ({100 * (~L['ok'].astype(bool)).mean() if len(L) else 0:.0f} %) | {len(S)} | "
                  f"{int((~S['ok'].astype(bool)).sum())} ({100 * (~S['ok'].astype(bool)).mean() if len(S) else 0:.0f} %) |")
    md.append("FTML_OK" if nanm == 0 and len(d) and float(d.max()) <= 1e-6 else "FTML_DIFF")
    out = os.path.join(gp.BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, "w").write("\n".join(md) + "\n")
    print("\n".join(md))


if __name__ == "__main__":
    main()
