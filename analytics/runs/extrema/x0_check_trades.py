#!/usr/bin/env python3
"""
x0 (часть 2): сверка векторного симулятора `extrema_stand` с независимой пошаговой реализацией исполнения (цикл по барам,
реальные цены без зеркалирования шорта) на всех сделках узлов из trades_<tag>.parquet по выбранным парам.

Правила исполнения (паспорт стенда): вход open[c + 1]; одна позиция на пару — сигнал c принимается, если c ≥ бара
исполнения прошлого выхода; на каждом баре удержания сначала стоп / тейк по high / low (открытие за уровнем → open;
оба в баре → стоп), затем выход по закрытию (переворот: бар подтверждения следующего пивота; барьер: H-й бар удержания)
с исполнением по open следующего бара; трейлинг — после проверок бара k, если на k подтверждён экстремум своего вида
(и k > c), стоп сдвигается к его цене ∓ 0.5 ATR14 (только в сторону сделки); конец данных — close последнего бара.

Запуск: python3 analytics/runs/extrema/x0_check_trades.py --data <dir> --trades runs/extrema/stand/x0/trades_x0t.parquet
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from analytics.runs.extrema import extrema_stand as es  # noqa: E402
from analytics.runs.ici.ici_events import load_pair  # noqa: E402
from analytics.signals import extrema_core as xc  # noqa: E402


def naive_trades(df: pd.DataFrame, sig: pd.DataFrame, nd: Dict, fy: int) -> List[Dict]:
    """Пошаговое исполнение узла по одной паре."""
    o, h, l, c = (df[k].to_numpy(float) for k in ("open", "high", "low", "close"))
    n = len(df)
    years = df.index.year.to_numpy()
    s_dir = nd["sgn"]
    sel = (sig["s"].to_numpy() == s_dir) & es.filter_mask(sig, nd["f"])
    S = sig[sel]
    own_conf = {int(r.c): float(r.a_px) - s_dir * es.STRUCT_PAD * float(r.atr_c)
                for r in sig[sig["s"].to_numpy() == s_dir].itertuples()}
    H = int(round(nd["bh"] / es.TF_HOURS[nd["tf"]])) if nd["bh"] > 0 else 0
    out, last_exit = [], -1
    for r in S.itertuples():
        t = int(r.c)
        if not (fy <= years[t] <= es.YEARS[-1]) or t + 1 > n - 1 or not np.isfinite(r.atr_c):
            continue
        if t < last_exit:
            continue
        e = t + 1
        en = o[e]
        a = float(r.atr_c)
        if nd["st"] == "none":
            stop = np.nan
        elif nd["st"] == "struct":
            stop = float(r.a_px) - s_dir * es.STRUCT_PAD * a
        else:
            stop = en - s_dir * float(nd["st"]) * a
        tp = en + s_dir * float(nd["tp"]) * a if float(nd["tp"]) > 0 else np.nan
        stop0 = stop
        rule_bar = int(r.nxt_c) if nd["ex"] == "rev" else -1
        fb, px, why = n - 1, c[n - 1], "eod"
        for k in range(e, n):
            if s_dir > 0:
                hit_s = np.isfinite(stop) and l[k] <= stop
                hit_t = np.isfinite(tp) and h[k] >= tp
            else:
                hit_s = np.isfinite(stop) and h[k] >= stop
                hit_t = np.isfinite(tp) and l[k] <= tp
            if hit_s:
                px = min(o[k], stop) if s_dir > 0 else max(o[k], stop)
                fb, why = k, ("trail" if stop != stop0 else "stop")
                break
            if hit_t:
                px = max(o[k], tp) if s_dir > 0 else min(o[k], tp)
                fb, why = k, "take"
                break
            is_rule = k == rule_bar
            is_bar = H > 0 and (k - e + 1) == H
            if is_rule or is_bar:
                if k + 1 <= n - 1:
                    fb, px, why = k + 1, o[k + 1], ("rule" if is_rule else "barrier")
                else:
                    fb, px, why = k, c[k], "eod"
                break
            if nd["ex"] == "trail" and k in own_conf and k > t:
                lv = own_conf[k]
                stop = lv if not np.isfinite(stop) else (max(stop, lv) if s_dir > 0 else min(stop, lv))
        pnl = es.NOTIONAL * s_dir * (px - en) / en - es.FEE * es.NOTIONAL * (1.0 + px / en)
        out.append({"t": t, "fbar": fb, "pnl": pnl, "why": why})
        last_exit = fb
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--trades", required=True)
    a = ap.parse_args()
    tr = pd.read_parquet(a.trades)
    data = Path(a.data)
    rep: Dict = {}
    for pair in sorted(tr["pair"].unique()):
        df = load_pair(data, pair, "2h")
        bf = xc.bar_features(df, "2h", es.read_funding(data, pair, df.index))
        for nid in sorted(tr["node"].unique()):
            nd = es.parse_node(nid)
            sig = xc.signal_table(df, nd["det"], bf)
            nv = pd.DataFrame(naive_trades(df, sig, nd, es.first_year(pair)))
            st = tr[(tr["node"] == nid) & (tr["pair"] == pair)].copy()
            st["fbar"] = st["t"] + 1 + st["bars"]
            st["why_s"] = [es.REASONS[int(w)] for w in st["why"]]
            m = nv.merge(st[["t", "fbar", "pnl", "why_s"]], on="t", how="outer", suffixes=("_nv", "_st"), indicator=True)
            both = m[m["_merge"] == "both"]
            key = f"{pair}|{nid}"
            rep[key] = {"n_naive": int(len(nv)), "n_stand": int(len(st)), "only_naive": int((m["_merge"] == "left_only").sum()),
                        "only_stand": int((m["_merge"] == "right_only").sum()),
                        "fbar_equal": bool((both["fbar_nv"] == both["fbar_st"]).all()),
                        "why_equal": bool((both["why"] == both["why_s"]).all()),
                        "max_abs_pnl_diff": float((both["pnl_nv"] - both["pnl_st"]).abs().max()) if len(both) else 0.0,
                        "why_counts": both["why"].value_counts().to_dict()}
            rep[key]["ok"] = bool(rep[key]["only_naive"] == 0 and rep[key]["only_stand"] == 0 and rep[key]["fbar_equal"]
                                  and rep[key]["why_equal"] and rep[key]["max_abs_pnl_diff"] < 1e-9)
    allok = all(v["ok"] for v in rep.values())
    out = Path(a.trades).parent / "check_trades.json"
    out.write_text(json.dumps({"pass": allok, "cells": rep}, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({"pass": allok, "cells": len(rep), "trades": int(sum(v["n_stand"] for v in rep.values())),
                      "bad": [k for k, v in rep.items() if not v["ok"]][:10]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
