#!/usr/bin/env python3
"""MACross-2H §27.19.2, батч z13 — расширение плацебо детектора состояния S в ДЕНЬГАХ.

Зачем: в z12 на точку приходилось 3 розыгрыша случайных флагов — разброс Σ IS у них (−133…+858 на базе)
шире эффекта детектора, перцентиль по трём точкам не определён. Здесь для двух точек, где детектор дал
плюс к опоре (база без ML, ETH-14 вето q0.8 — обе без EmV), добавляются розыгрыши 4…10 при пороге 25 %
(тот же, что `z12_*_s25`): случайные флаги с ТОЙ ЖЕ долей по годам, что у детектора.

Генерирует CSV `<stem>_thr<...>_placeboK.csv` (K = 4..10) и конфиги `z13_<точка>_plK`.
2 точки × 7 = 14 конфигов × 5 лет = 70 прогонов.
Запуск на VPS-2 (host python3): python3 analytics/runs/_m2h_zec_z13_placebo.py --write
"""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path

import numpy as np
import pandas as pd

POINTS = [("z8_z1_zec_e520_s3_h36", "base", "base"), ("z9_cmp_eth14_n_q80", "eth14_n_q80", "XGBoostMultiMACross")]
CSV_DIR_HOST = "/root/freqtrade-ai/configs/regime2h_state"
CSV_DIR_CONT = "/freqtrade/user_data/configs/regime2h_state"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--detector", default="/root/freqtrade-ai/analytics/runs/m2h/zec_state/detector")
    ap.add_argument("--configs", default="/root/freqtrade-ai/configs/pairs/m2h")
    ap.add_argument("--queue", default="/root/freqtrade-ai/run_queue_z13.tsv")
    ap.add_argument("--grid", default="/root/freqtrade-ai/analytics/runs/m2h/zec_track/z13_grid.csv")
    ap.add_argument("--draws", type=int, default=7)
    ap.add_argument("--first", type=int, default=4)
    ap.add_argument("--csv-dir", default=CSV_DIR_HOST, help="куда писать CSV (в docker — смонтированный путь)")
    ap.add_argument("--write", action="store_true")
    a = ap.parse_args()
    det = Path(a.detector)
    meta = json.load(open(next(det.glob("*_meta.json"))))
    stem, thr = meta["stem"], meta["thresholds"]
    mid = sorted(thr.keys())[1]                       # доля 25 %
    tag = f"thr{int(round(thr[mid] * 1000)):03d}"
    src_csv = pd.read_csv(det / f"{stem}_{tag}.csv")
    src_csv["date"] = pd.to_datetime(src_csv["date"], utc=True)
    flag = src_csv["regime_bad_prob"].to_numpy(float)
    yr = src_csv["date"].dt.year.to_numpy()
    rng = np.random.default_rng(2026)
    out_dir = Path(a.csv_dir)
    made = []
    for k in range(a.first, a.first + a.draws):
        pl = np.full(len(flag), np.nan)
        for y in np.unique(yr):
            m = (yr == y) & np.isfinite(flag)
            if m.sum() == 0:
                continue
            idx = np.flatnonzero(m)
            pl[idx] = 0.0
            n_flag = int(np.nansum(flag[m]))
            if n_flag:
                pl[rng.choice(idx, size=n_flag, replace=False)] = 1.0
        name = f"{stem}_{tag}_placebo{k}.csv"
        if a.write:
            out_dir.mkdir(parents=True, exist_ok=True)
            pd.DataFrame({"date": src_csv["date"], "regime_bad_prob": pl}).to_csv(out_dir / name, index=False)
        made.append(name)
    cdir = Path(a.configs)
    queue, grid = [], ["cfg;точка;вариант;csv"]
    for src, short, model in POINTS:
        base = json.loads((cdir / f"{src}.json").read_text())
        for k, csv in zip(range(a.first, a.first + a.draws), made):
            c = copy.deepcopy(base)
            c.setdefault("macross", {})["regime"] = {"enabled": True, "gate_p": 0.5, "file": f"{CSV_DIR_CONT}/{csv}"}
            name = f"z13_{short}_pl{k}"
            if "freqai" in c:
                c["freqai"]["identifier"] = name
            c["bot_name"] = f"MACross-2H-{name}"
            if a.write:
                (cdir / f"{name}.json").write_text(json.dumps(c, indent=2, ensure_ascii=False))
            queue.append(f"ZEC\tm2h/{name}\t-\t{model}")
            grid.append(f"{name};{src};pl{k};{csv}")
    if a.write:
        Path(a.queue).write_text("\n".join(queue) + "\n")
        Path(a.grid).write_text("\n".join(grid) + "\n")
    print(f"CSV плацебо: {len(made)}; конфигов {len(queue)} ({'записаны' if a.write else 'НЕ записаны'}), прогонов {len(queue) * 5}")


if __name__ == "__main__":
    main()
