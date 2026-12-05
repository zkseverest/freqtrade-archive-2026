"""
Grid-Range m3 (бриф `agent/factory/briefs/Grid_Range_ML_2026-10.md` §10.3): плечо 5 и 10 во freqtrade с ликвидациями — строки в таблицу пользователя рядом с плечом 3.

    bash runs/run_py_m3.sh analytics/runs/grid_range/gl_m3_lev.py --nums 1 2 4 6 7 9 11 13 15

Источники: единые результаты (слияние частей) — плечо 3: `out/m3/merge_map.json` (m3_n<№>), плечо 5 / 10: `out/m3/merge_map_lev.json` (m3_l05_n<№> / m3_l10_n<№>);
логи freqtrade частей `runs/bt/<тег>_p<k>.txt` (строки LIQ движка, флаг liq_log).
По строке: стороны, сд./год, PF по годам, PF мин / ср, Σ 2022–2025, USDT/год (на пару), просадка IS, доход %/год на K = пик маржи + 2 × просадка, 2026, плечо, ликвидаций (N, Σ —
exit_reason liquidation), стопов за ценой ликвидации (стоп исполнен дальше цены ликвидации), доля сделок с полной решёткой, у которых ликвидация ближе стопа (лог LIQ).
Выход: out/m3/lev_table.md / .csv.
"""
from __future__ import annotations

import argparse
import glob
import json
import os
import sys
from typing import Dict, List

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gl_m3_common import IS_YEARS, T_IS0, T_IS1, daily, load_ft, max_dd, peaks, pf  # noqa: E402
from gl_m2_nodes import TOP15  # noqa: E402
from gl_nodes import CARRIER_NODES  # noqa: E402

OUT = "/home/dev/trade/analytics/runs/grid_range/out"
BT_LOG = "/home/dev/trade/runs_bt"
D0, D1 = pd.Timestamp("2022-01-01", tz="UTC"), pd.Timestamp("2026-10-01", tz="UTC")


def liq_log(tag: str) -> pd.DataFrame:
    """Строки LIQ логов частей: первая запись полной решётки на сделку (пара, вход)."""
    rows = []
    for f in sorted(glob.glob(os.path.join(BT_LOG, f"{tag}_p*.txt"))):
        for line in open(f, errors="ignore"):
            k = line.find("LIQ|")
            if k < 0:
                continue
            p = line[k:].strip().split("|")
            if len(p) < 10:
                continue
            rows.append({"pair": p[1], "open": p[2], "side": p[3], "liq": float(p[4]), "stop": float(p[5]), "avg": float(p[6]), "legs": int(p[7]),
                         "levels": int(p[8])})
    df = pd.DataFrame(rows)
    if df.empty:
        return df
    df = df.drop_duplicates(["pair", "open"], keep="first")
    df["liq_closer"] = np.where(df["side"] == "L", df["liq"] > df["stop"], df["liq"] < df["stop"])
    df["liq_dist"] = np.abs(df["avg"] - df["liq"]) / df["avg"]
    df["stop_dist"] = np.abs(df["avg"] - df["stop"]) / df["avg"]
    return df


def row(num: int, lev: int, zp: str, tag: str) -> Dict:
    tr, s = load_ft(zp)
    t = next(x for x in TOP15 if x[0] == num)
    sides = {"both": "обе", "long": "лонг", "short": "шорт"}[CARRIER_NODES[t[1]].get("sides", "both")]
    didx = pd.date_range(D0, D1 - pd.Timedelta(days=1), freq="D", tz="UTC")
    d = daily(tr, didx)
    ti = tr[tr["year"].isin(IS_YEARS)]
    dd, _, t_lo = max_dd(d[d.index < T_IS1])
    mpk, ppk = peaks(tr, T_IS0, T_IS1)
    pfs = [pf(ti.loc[ti["year"] == y, "profit_abs"]) for y in IS_YEARS]
    usd = float(ti["profit_abs"].sum()) / len(IS_YEARS)
    K = mpk + 2.0 * dd
    liq = tr[tr["exit_reason"] == "liquidation"]
    lg = liq_log(tag) if lev != 3 else pd.DataFrame()
    # экспорт сделок бэктеста не содержит цены ликвидации → берём её из лога движка (сделки с полной решёткой)
    st = tr[tr["exit_reason"].isin(("stop_loss", "trailing_stop_loss"))].copy()
    if len(lg):
        lp = dict(zip(zip(lg["pair"], lg["open"]), lg["liq"]))
        st["liq_px"] = [lp.get((p, o.isoformat()), np.nan) for p, o in zip(st["pair"], st["open"])]
    else:
        st["liq_px"] = np.nan
    st = st[st["liq_px"].notna()]
    beyond = st[np.where(st["is_short"], st["close_rate"] > st["liq_px"], st["close_rate"] < st["liq_px"])]
    t26 = tr[tr["year"] == 2026]
    worst = float(tr["profit_abs"].min())
    return {"num": num, "words": f"{t[3]} [{t[1]} · {t[2]}]", "sides": sides, "lev": lev, "filename": os.path.basename(zp)[:-4], "N_yr": len(ti) / len(IS_YEARS),
            **{f"PF{y}": p for y, p in zip(IS_YEARS, pfs)}, "PFmin": min(pfs), "PFmean": float(np.mean(pfs)), "S_IS": float(ti["profit_abs"].sum()), "usd_yr": usd,
            "usd_pair": usd / max(1, tr["pair"].nunique()), "DD": dd, "DD_lo": str(t_lo.date()) if t_lo is not None else "", "mrg_pk": mpk, "pos_pk": ppk, "K": K,
            "roc": 100.0 * usd / K if K > 0 else float("nan"), "S2026": float(t26["profit_abs"].sum()), "N2026": len(t26), "PF2026": pf(t26["profit_abs"]),
            "liq_N": len(liq), "liq_S": float(liq["profit_abs"].sum()), "liq_N_IS": int(liq["year"].isin(IS_YEARS).sum()),
            "stop_beyond_N": len(beyond), "stop_beyond_S": float(beyond["profit_abs"].sum()), "worst": worst,
            "full_N": len(lg), "full_liq_closer": int(lg["liq_closer"].sum()) if len(lg) else 0,
            "full_share": float(lg["liq_closer"].mean()) if len(lg) else float("nan"),
            "liq_dist_med": float(lg["liq_dist"].median()) if len(lg) else float("nan"), "stop_dist_med": float(lg["stop_dist"].median()) if len(lg) else float("nan")}


def fmt(x: float, nd: int = 2) -> str:
    return "∞" if np.isinf(x) else ("—" if np.isnan(x) else f"{x:.{nd}f}")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--nums", nargs="+", type=int, default=[1, 2, 4, 6, 7, 9, 11, 13, 15])
    a = ap.parse_args()
    m3 = {r["tag"]: r for r in json.load(open(os.path.join(OUT, "m3", "merge_map.json")))}
    ml = {r["tag"]: r for r in json.load(open(os.path.join(OUT, "m3", "merge_map_lev.json")))}
    rows: List[Dict] = []
    for n in a.nums:
        for lev in (3, 5, 10):
            tag = f"m3_n{n:02d}" if lev == 3 else f"m3_l{lev:02d}_n{n:02d}"
            src = m3 if lev == 3 else ml
            if tag not in src or not src[tag].get("ok"):
                print(f"нет {tag}")
                continue
            rows.append(row(n, lev, src[tag]["zip"], tag))
            r = rows[-1]
            print(f"№ {n} ×{lev}: Σ IS {r['S_IS']:+.0f} DD {r['DD']:.0f} K {r['K']:.0f} roc {r['roc']:.1f} ликвидаций {r['liq_N']} ({r['liq_S']:+.0f}) "
                  f"полная решётка {r['full_N']}, ликвидация ближе стопа {r['full_liq_closer']}", flush=True)
    df = pd.DataFrame(rows)
    df.to_csv(os.path.join(OUT, "m3", "lev_table.csv"), index=False)
    L = ["# Grid m3 §10.3 — плечо 3 / 5 / 10 во freqtrade (36 пар, единые результаты; isolated, стейк 100 на ногу = маржа; IS 2022–2025, 2026 — январь–сентябрь)", "",
         "Доход — USDT/год ÷ K, K = пик маржи (по ордерам) + 2 × просадка IS. Ликвидаций — exit_reason liquidation (N, Σ USDT). «Стоп за ликвидацией» — сделки с полной решёткой, "
         "стоп исполнен дальше цены ликвидации из лога движка (свеча прошла обе цены; freqtrade проверяет стоп первым). «Полная решётка: ликв. ближе стопа» — из лога движка (liq_log): "
         "сделки, у которых открыты все ноги, и доля "
         "тех, у кого цена ликвидации ближе стопа; медианы расстояний от средней цены до ликвидации / до стопа.", "",
         "| № | узел | стороны | плечо | сд./год | PF 22 / 23 / 24 / 25 | PF мин / ср | Σ 22–25 | USDT/год (на пару) | просадка | пик маржи | доход %/год | 2026 Σ (N, PF) | "
         "ликвидаций N / Σ | стоп за ликвидацией N / Σ | худшая сделка | полная решётка: ликв. ближе стопа | расст. до ликв. / до стопа (медиана) | Filename |",
         "|---|---|---|---:|---:|---|---|---:|---|---:|---:|---:|---|---|---|---:|---|---|---|"]
    for r in rows:
        fs = f"{r['full_liq_closer']} из {r['full_N']} ({100 * r['full_share']:.0f} %)" if r["full_N"] else "—"
        dist = f"{100 * r['liq_dist_med']:.1f} % / {100 * r['stop_dist_med']:.1f} %" if r["full_N"] else "—"
        L.append(f"| {r['num']} | {r['words']} | {r['sides']} | {r['lev']} | {r['N_yr']:.0f} | {' / '.join(fmt(r[f'PF{y}']) for y in IS_YEARS)} | "
                 f"{fmt(r['PFmin'])} / {fmt(r['PFmean'])} | {r['S_IS']:+.0f} | {r['usd_yr']:+.0f} ({r['usd_pair']:+.1f}) | {r['DD']:.0f} | {r['mrg_pk']:.0f} | {fmt(r['roc'], 1)} | "
                 f"{r['S2026']:+.0f} ({r['N2026']}, {fmt(r['PF2026'])}) | {r['liq_N']} / {r['liq_S']:+.0f} | {r['stop_beyond_N']} / {r['stop_beyond_S']:+.0f} | {r['worst']:+.0f} | "
                 f"{fs} | {dist} | {r['filename']} |")
    md = "\n".join(L)
    open(os.path.join(OUT, "m3", "lev_table.md"), "w").write(md + "\n")
    print(md)
    print("LEV_OK")


if __name__ == "__main__":
    main()
