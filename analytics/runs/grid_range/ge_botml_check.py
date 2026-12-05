"""
Grid 1h, часть 7, цикл 3 (бриф §2.7 п. 1, §2.4; #43 паритет лаборатория ↔ движок): офлайн-сверка кода модели в боте (`ge_botml.py`) с данными исследования —
  (1) признаки набора головы по свечам, обрезанным как у бота (с --from: прогрев freqtrade = 12 мес. + startup 2400 ч до trade_from 2022-01-01), против кэша части 1 /
      out/e_feat на сетапах F1а-фин ≥ 2021-07-01: max |Δ|, доля |Δ| > 1e-4 · (1 + |x|), расхождения NaN;
  (2) метка головы против out/e_lab/<car> (y_<голова>);
  (3) --wf: walk-forward моделью ботов на признаках и метках бота (все пары) против дампа --dump (&-<голова> на сетапах): max |Δ| прогноза, совпадение до 1e-6.
    bash runs/grid_1h4h_p7/run_py2.sh analytics/runs/grid_range/ge_botml_check.py --set R15x --head extw12 --dump e_rx_a200 --wf --out out/e_32/botml_check.md
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, "/home/dev/trade")
sys.path.insert(0, "/home/dev/trade/analytics")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ge_botml as gb  # noqa: E402
import ge_pool as gp  # noqa: E402
from analytics.signals import mr_pool  # noqa: E402

DATA = "/home/dev/trade/user-data-ai/data"


def candles(pair: str, t_from: pd.Timestamp) -> pd.DataFrame:
    """1h-свечи пары с диска с момента t_from (как кадр freqtrade после прогрева); индекс — начало бара UTC."""
    d = pd.read_feather(os.path.join(DATA, "binance", "futures", f"{pair}_USDT_USDT-1h-futures.feather"))
    d["date"] = pd.to_datetime(d["date"], utc=True)
    d = d[d["date"] >= t_from].set_index("date")[["open", "high", "low", "close", "volume"]].astype(float)
    return d


def funding(pair: str) -> pd.DataFrame:
    p = os.path.join(DATA, "binance", "futures", f"{pair}_USDT_USDT-1h-funding_rate.feather")
    return pd.read_feather(p) if os.path.exists(p) else pd.DataFrame()


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--car", default="f1a")
    ap.add_argument("--set", default="R15x")
    ap.add_argument("--head", default="extw12")
    ap.add_argument("--from", dest="t_from", default="2020-09-23")
    ap.add_argument("--pairs", nargs="*", default=None)
    ap.add_argument("--dump", default="")
    ap.add_argument("--wf", action="store_true")
    ap.add_argument("--min-rows", type=int, default=200)
    ap.add_argument("--threads", type=int, default=4)
    ap.add_argument("--ix-recalc", action="store_true", help="ix_* пересчётом по свечам от уровня MAJ (по умолчанию — таблица idx_pairs_1h, как исследование)")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    t0 = time.time()
    sets = json.load(open(os.path.join(gp.BASE, "out", "e_2", "sets_f1a.json")))
    fs = list(sets[a.set][a.head])
    feats = [f for f in fs if f != "side"]
    cf = [f for f in feats if not f.startswith(gb.NEW_PREFIX)]
    nf = [f for f in feats if f.startswith(gb.NEW_PREFIX)]
    maj = gb.read_maj(os.path.join(DATA, "indices"))
    pairs = a.pairs or sorted(x[:-8] for x in os.listdir(os.path.join(gp.BASE, "out", "e_lab", a.car)) if x.endswith(".feather"))
    tf_ = pd.Timestamp(a.t_from, tz="UTC")
    t_dp = pd.Timestamp("2021-07-01", tz="UTC")
    stat: Dict[str, Dict] = {f: {"max": 0.0, "bad": 0, "nan": 0, "n": 0} for f in feats}
    lab_bad, lab_n = 0, 0
    blocks = []
    for p in mr_pool.pair_order(pairs):
        df = candles(p, tf_)
        X = gb.build_features(df, feats, maj=maj, fund=funding(p), ix_table=None if a.ix_recalc else gb.read_ix_pairs(os.path.join(DATA, "indices"), p, feats))
        lab = pd.read_feather(os.path.join(gp.BASE, "out", "e_lab", a.car, f"{p}.feather"), columns=["date", "setup", f"y_{a.head}"])
        lab["date"] = pd.to_datetime(lab["date"], utc=True)
        lab = lab.set_index("date").reindex(X.index)
        su = lab["setup"].fillna(0).to_numpy().astype(np.int8)
        rows = np.flatnonzero(su != 0)
        Tn = X.index.as_unit("ns").asi8
        yb = gb.LABELS[a.head](df["high"].to_numpy(dtype=float), df["low"].to_numpy(dtype=float), rows, su[rows])
        blocks.append({"pair": p, "T": Tn[rows].astype(np.int64), "side": su[rows], "rows": rows,
                       "X": np.column_stack([su[rows].astype(np.float32) if f == "side" else X[f].to_numpy(dtype=np.float32)[rows] for f in fs]),
                       "Y": {a.head: yb}})
        chk = rows[X.index[rows] >= t_dp]
        c = pd.read_feather(os.path.join(gp.CACHE, f"{p}.feather"), columns=["date"] + cf)
        c["date"] = pd.to_datetime(c["date"], utc=True)
        ref = c.set_index("date").reindex(X.index[chk])
        if nf:
            fe = pd.read_feather(os.path.join(gp.FEAT, f"{p}.feather"), columns=["date"] + nf)
            fe["date"] = pd.to_datetime(fe["date"], utc=True)
            ref = ref.join(fe.set_index("date").reindex(X.index[chk]))
        for f in feats:
            x, r = X[f].to_numpy(dtype=np.float64)[chk], ref[f].to_numpy(dtype=np.float64)
            both = np.isfinite(x) & np.isfinite(r)
            d = np.abs(x[both] - r[both])
            s = stat[f]
            s["n"] += int(len(chk))
            s["nan"] += int((np.isfinite(x) != np.isfinite(r)).sum())
            if len(d):
                s["max"] = max(s["max"], float(d.max()))
                s["bad"] += int((d > 1e-4 * (1 + np.abs(r[both]))).sum())
        yl = lab[f"y_{a.head}"].to_numpy(dtype=np.float64)[rows]
        ok = X.index[rows] >= t_dp
        lab_n += int(ok.sum())
        lab_bad += int(((np.isfinite(yl) != np.isfinite(yb)) | (np.isfinite(yl) & np.isfinite(yb) & (yl != yb)))[ok].sum())
        print(f"  {p}: сетапов {len(rows)} · {time.time() - t0:.0f} с", flush=True)
    md = [f"# Сверка модели в боте (ge_botml) с исследованием — {a.set} / {a.head}, свечи с {a.t_from}, сетапы {a.car} ≥ 2021-07-01", "",
          "| признак | сетапов | max abs Δ | |Δ| > 1e-4·(1+|x|) | расхождений NaN |", "|---|---:|---:|---:|---:|"]
    for f in feats:
        s = stat[f]
        md.append(f"| {f} | {s['n']} | {s['max']:.2e} | {s['bad']} | {s['nan']} |")
    md += ["", f"Метка {a.head}: расхождений {lab_bad} из {lab_n} (NaN-несовпадения и значения)."]
    if a.wf:
        mr_pool.MIN_TRAIN_ROWS = int(a.min_rows)
        wf = gp.walk_forward(blocks, fs, {a.head: fs}, [a.head], "2021-07-01", "2026-10-16", 30, 365, 42, a.threads)
        if a.dump:
            mx, n, eq, nanm = 0.0, 0, 0, 0
            for b in blocks:
                d = pd.read_feather(os.path.join(gp.PRED, a.dump, f"{b['pair']}.feather"), columns=["date", f"&-{a.head}"])
                d["date"] = pd.to_datetime(d["date"], utc=True)
                ref = d.set_index("date")[f"&-{a.head}"].reindex(pd.DatetimeIndex(b["T"], tz="UTC")).to_numpy(dtype=np.float64)
                pv = wf["P"][b["pair"]][a.head].astype(np.float64)
                both = np.isfinite(pv) & np.isfinite(ref)
                nanm += int((np.isfinite(pv) != np.isfinite(ref)).sum())
                if both.any():
                    mx = max(mx, float(np.abs(pv[both] - ref[both]).max()))
                    eq += int((np.abs(pv[both] - ref[both]) <= 1e-6).sum())
                n += int(both.sum())
            md += ["", f"Прогноз walk-forward (мин. строк {a.min_rows}) против дампа {a.dump}: сетапов с прогнозом {n}, совпадает до 1e-6 — {eq} ({100 * eq / max(n, 1):.2f} %), "
                       f"max abs Δ {mx:.2e}, расхождений NaN {nanm}; окон с моделью {sum(1 for r in wf['log'] if r[3])} из {wf['windows']}."]
            md.append("BOTML_WF_OK" if nanm == 0 and eq == n else "BOTML_WF_DIFF")
    os.makedirs(os.path.dirname(os.path.join(gp.BASE, a.out)), exist_ok=True)
    open(os.path.join(gp.BASE, a.out), "w").write("\n".join(md) + "\n")
    print("\n".join(md))
    print(f"BOTML_CHECK_DONE {time.time() - t0:.0f} с")


if __name__ == "__main__":
    main()
