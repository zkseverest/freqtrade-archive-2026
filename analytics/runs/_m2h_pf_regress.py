#!/usr/bin/env python3
"""Регрессия портфельного конфига (macross_pairs, движок MACrossBaseline_2h с резолвером _bp) против
одиночных прогонов тех же линеек: сделки по паре обязаны совпасть бит-в-бит (open, close, сторона, profit_abs).
Запуск в docker на VPS-2: python3 /freqtrade/analytics/runs/_m2h_pf_regress.py --bot pfr34 --years 2024 2025
"""
from __future__ import annotations

import argparse
import json
import zipfile
from pathlib import Path

import pandas as pd

REF = {"pfr34d": {"LTC/USDT:USDT": "v2l_ltc_i035m20", "IOTA/USDT:USDT": "v2l_iota_atr20", "XLM/USDT:USDT": "v2l_xlm_time",
                  "DOT/USDT:USDT": "v2l_dot_time", "TRX/USDT:USDT": "v2l_trx_tc50", "ADA/USDT:USDT": "v2l_ada_i035m20", "ZEC/USDT:USDT": "v2l_zec_wa"},
       "pfr34": {"BNB/USDT:USDT": "v2l_bnb_wa", "DASH/USDT:USDT": "v2l_dash_wa", "IOTA/USDT:USDT": "v2l_iota_atr20", "XLM/USDT:USDT": "v2l_xlm_time",
                 "ETH/USDT:USDT": "v2l_eth_dq75", "LTC/USDT:USDT": "v2l_ltc_i035m20"},
       "pfr35": {"DASH/USDT:USDT": "v2b_dash_prev", "IOTA/USDT:USDT": "v2b_iota_r1", "AVAX/USDT:USDT": "v2b_avax_r1", "LTC/USDT:USDT": "v2b_ltc_r2",
                 "DOT/USDT:USDT": "v2b_dot_r1", "XLM/USDT:USDT": "v2b_xlm_prev", "BNB/USDT:USDT": "v2b_bnb_r2", "SOL/USDT:USDT": "v2b_sol_prev",
                 "1INCH/USDT:USDT": "v2b_1inch_r1"}}


def trades(z: Path) -> pd.DataFrame:
    if not z.exists():
        return pd.DataFrame()
    with zipfile.ZipFile(z) as zf:
        name = [n for n in zf.namelist() if n.endswith(".json") and not n.endswith("_config.json")][0]
        d = json.load(zf.open(name))
    t = pd.DataFrame(list(d["strategy"].values())[0]["trades"])
    if t.empty:
        return t
    return t[["pair", "open_date", "close_date", "is_short", "profit_abs", "exit_reason"]].copy()


def key(t: pd.DataFrame) -> set:
    return {(r.pair, r.open_date, r.close_date, bool(r.is_short), round(float(r.profit_abs), 4)) for r in t.itertuples()}


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--bot", required=True)
    ap.add_argument("--years", nargs="+", type=int, default=[2024, 2025])
    ap.add_argument("--zips", default="/freqtrade/backtest_results/m2h/m2h")
    a = ap.parse_args()
    zdir = Path(a.zips)
    tot_ok = tot_n = 0
    for y in a.years:
        P = trades(zdir / f"{a.bot}_{y}.zip")
        if P.empty:
            print(f"{y}: портфельного zip нет или сделок 0"); continue
        for pair, ref in REF[a.bot].items():
            R = trades(zdir / f"{ref}_{y}.zip")
            p = P[P.pair == pair]
            kp, kr = key(p), key(R)
            same = len(kp & kr)
            tot_ok += same; tot_n += max(len(kp), len(kr))
            flag = "OK" if kp == kr else "РАСХОЖДЕНИЕ"
            extra = ""
            if kp != kr:
                # мягкая проверка: совпадение по датам без profit (различие стейка/округления)
                dp = {(x[1], x[2], x[3]) for x in kp}; dr = {(x[1], x[2], x[3]) for x in kr}
                extra = f" · по датам совпало {len(dp & dr)}/{max(len(dp), len(dr))}; Σ портфель {p.profit_abs.sum():+.1f} против эталон {R.profit_abs.sum():+.1f}"
            print(f"{y} {pair:16s} {ref:20s}: портфель {len(kp):3d} · эталон {len(kr):3d} · совпало {same:3d} → {flag}{extra}")
    print(f"ИТОГО совпало {tot_ok}/{tot_n}")


if __name__ == "__main__":
    main()
