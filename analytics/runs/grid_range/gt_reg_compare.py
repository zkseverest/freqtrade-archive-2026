"""
Grid TF (фабрика Grid_TF_Compare, t·0): регрессии стенда.
  pairs — pairs.csv нового прогона против эталонного (узел нового → узел эталона), только пары списка: N и Σ по паре × году (Σ ±1e-6 отн.);
  same  — два каталога out/<tag> бит-в-бит: summary.csv, pairs.csv побайтно, trades.feather через DataFrame.equals (до / после правки ядра);
  zip   — сделки стенда (узел) против сделок freqtrade-zip (эталон ref2h m3, 36 пар) на парах списка: совпадение (пара, вход, сторона), Δpnl по совпавшим,
          разложение несовпавших: «занято» (пара в другой сделке другой стороны сверки) / «нет пересечения» (гейт / прочее).
    python analytics/runs/grid_range/gt_reg_compare.py pairs --new out/t_0r2_pre --ref out/ref_f1_fin_s0 --map 0:0 1:1 [--pairs ...]
    python analytics/runs/grid_range/gt_reg_compare.py same --a out/t_0r2_pre --b out/t_0r2_post
    python analytics/runs/grid_range/gt_reg_compare.py zip --new out/t_0r2_pre --node 2 --zip runs/grid_tf/ref2h/backtest-result-2026-10-14_15-24-18.zip
"""
from __future__ import annotations

import argparse
import filecmp
import json
import os
import zipfile
from typing import Dict, List

import numpy as np
import pandas as pd

BASE = "/home/dev/trade/analytics/runs/grid_range"
PAIRS = "TRX LTC XRP ETH 1INCH EGLD DOGE ZEC AAVE NEAR".split()


def p(path: str) -> str:
    """Путь относительно каталога grid_range (если не абсолютный)."""
    return path if os.path.isabs(path) or path.startswith("runs/") else os.path.join(BASE, path)


def cmd_pairs(a: argparse.Namespace) -> None:
    new = pd.read_csv(os.path.join(p(a.new), "pairs.csv"))
    ref = pd.read_csv(os.path.join(p(a.ref), "pairs.csv"))
    ok_all = True
    for m in a.map:
        kn, kr = (int(x) for x in m.split(":"))
        n = new[(new["node"] == kn) & new["pair"].isin(a.pairs)].set_index(["pair", "year"])
        r = ref[(ref["node"] == kr) & ref["pair"].isin(a.pairs)].set_index(["pair", "year"])
        j = n[["N", "sum"]].join(r[["N", "sum"]], how="outer", lsuffix="_new", rsuffix="_ref")
        j["dN"] = j["N_new"].fillna(0) - j["N_ref"].fillna(0)
        j["dS"] = j["sum_new"].fillna(0) - j["sum_ref"].fillna(0)
        bad = j[(j["dN"] != 0) | (j["dS"].abs() > 1e-6 * j["sum_ref"].abs().clip(lower=1.0))]
        tot = (j["N_new"].sum(), j["N_ref"].sum(), j["sum_new"].sum(), j["sum_ref"].sum())
        print(f"узел {kn} ↔ эталон {kr}: строк {len(j)}, расхождений {len(bad)}; N {tot[0]:.0f} / {tot[1]:.0f}; Σ {tot[2]:.2f} / {tot[3]:.2f}")
        if len(bad):
            ok_all = False
            print(bad.to_string())
    print("PAIRS_OK" if ok_all else "PAIRS_DIFF")


def cmd_same(a: argparse.Namespace) -> None:
    da, db = p(a.a), p(a.b)
    ok = True
    for f in ("summary.csv", "pairs.csv"):
        same = filecmp.cmp(os.path.join(da, f), os.path.join(db, f), shallow=False)
        ok &= same
        print(f"{f}: {'побайтно' if same else 'РАЗЛИЧАЕТСЯ'}")
    ta = pd.read_feather(os.path.join(da, "trades.feather"))
    tb = pd.read_feather(os.path.join(db, "trades.feather"))
    eq = ta.equals(tb)
    ok &= eq
    print(f"trades.feather: {len(ta)} / {len(tb)} сделок — {'равны' if eq else 'РАЗЛИЧАЮТСЯ'}")
    print("SAME_OK" if ok else "SAME_DIFF")


def zip_trades(path: str) -> pd.DataFrame:
    """Сделки из zip бэктеста freqtrade: пара (база), вход (UTC), сторона, pnl, причина, enter_tag, выход."""
    with zipfile.ZipFile(path) as z:
        name = [n for n in z.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        data = json.loads(z.read(name))
    rows: List[Dict] = []
    for strat, res in data["strategy"].items():
        for t in res["trades"]:
            rows.append({"pair": t["pair"].split("/")[0], "open": pd.Timestamp(t["open_date"]).tz_convert("UTC"),
                         "close": pd.Timestamp(t["close_date"]).tz_convert("UTC"), "side": -1 if t.get("is_short") else 1,
                         "pnl": float(t["profit_abs"]), "reason": t.get("exit_reason"), "tag": t.get("enter_tag"), "strategy": strat})
    return pd.DataFrame(rows)


def cmd_zip(a: argparse.Namespace) -> None:
    st = pd.read_feather(os.path.join(p(a.new), "trades.feather"))
    st = st[(st["node"] == a.node) & st["pair"].isin(a.pairs)].copy()
    st["open"] = pd.to_datetime(st["open"], utc=True)
    st["close"] = st["open"] + pd.to_timedelta(st["dur_h"], unit="h")
    zt = zip_trades(p(a.zip))
    zt = zt[zt["pair"].isin(a.pairs)].copy()
    lo, hi = pd.Timestamp(a.start, tz="UTC"), pd.Timestamp(a.end, tz="UTC")
    st = st[(st["open"] >= lo) & (st["open"] < hi)]
    zt = zt[(zt["open"] >= lo) & (zt["open"] < hi)]
    key = ["pair", "open", "side"]
    m = st.merge(zt, on=key, how="outer", suffixes=("_st", "_ft"), indicator=True)
    both = m[m["_merge"] == "both"].copy()
    both["d"] = both["pnl_st"] - both["pnl_ft"]
    only_ft = m[m["_merge"] == "right_only"]
    only_st = m[m["_merge"] == "left_only"]

    def busy(row: pd.Series, other: pd.DataFrame) -> bool:
        """Пара занята в другой выборке открытой сделкой в момент входа row (цепочки разошлись)."""
        o = other[(other["pair"] == row["pair"]) & (other["open"] < row["open"]) & (other["close"] > row["open"])]
        return len(o) > 0

    ft_busy = sum(busy(r, st) for _, r in only_ft.iterrows())
    st_busy = sum(busy(r, zt) for _, r in only_st.iterrows())
    print(f"узел {a.node} ↔ {os.path.basename(a.zip)} · пары {len(a.pairs)} · вход {a.start} … {a.end}")
    print(f"  сделок: стенд {len(st)}, freqtrade {len(zt)}; совпало (пара, вход, сторона) {len(both)} "
          f"({100 * len(both) / max(len(zt), 1):.1f} % от freqtrade)")
    if len(both):
        q = both["d"].abs()
        rel = q / both["pnl_ft"].abs().clip(lower=1.0)
        print(f"  Δpnl по совпавшим: Σ стенд {both['pnl_st'].sum():.2f} / freqtrade {both['pnl_ft'].sum():.2f}; |Δ| медиана {q.median():.4f}, "
              f"p95 {q.quantile(0.95):.4f}, макс {q.max():.4f}; |Δ| ≤ 0.1 % от |pnl|: {100 * (rel <= 0.001).mean():.1f} %; "
              f"≤ 1 %: {100 * (rel <= 0.01).mean():.1f} %; стоп-исход совпал (стенд stop ⇔ freqtrade *stop*): "
              f"{100 * ((both['reason_st'].astype(str) == 'stop') == both['reason_ft'].astype(str).str.contains('stop')).mean():.1f} %")
        print("  причины (стенд × freqtrade):")
        print(pd.crosstab(both["reason_st"], both["reason_ft"]).to_string())
        worst = both.reindex(q.sort_values(ascending=False).index).head(a.show)
        print(worst[["pair", "open", "side", "pnl_st", "pnl_ft", "d", "reason_st", "reason_ft", "dur_h"]].to_string(index=False))
    print(f"  только freqtrade: {len(only_ft)} (пара занята сделкой стенда: {ft_busy}; без пересечения — гейт/прочее: {len(only_ft) - ft_busy})")
    print(f"  только стенд: {len(only_st)} (пара занята сделкой freqtrade: {st_busy}; без пересечения — отсеяно гейтом m3: {len(only_st) - st_busy})")
    if len(only_ft) - ft_busy > 0:
        free = [r for _, r in only_ft.iterrows() if not busy(r, st)]
        print("  ⚠️ сделки freqtrade без пары в стенде и без занятости (первые):")
        print(pd.DataFrame(free)[["pair", "open", "side", "pnl_ft", "reason_ft", "tag"]].head(a.show).to_string(index=False))


def main() -> None:
    ap = argparse.ArgumentParser()
    sp = ap.add_subparsers(dest="cmd", required=True)
    a1 = sp.add_parser("pairs")
    a1.add_argument("--new", required=True)
    a1.add_argument("--ref", required=True)
    a1.add_argument("--map", nargs="+", required=True)
    a1.add_argument("--pairs", nargs="*", default=PAIRS)
    a2 = sp.add_parser("same")
    a2.add_argument("--a", required=True)
    a2.add_argument("--b", required=True)
    a3 = sp.add_parser("zip")
    a3.add_argument("--new", required=True)
    a3.add_argument("--node", type=int, required=True)
    a3.add_argument("--zip", required=True)
    a3.add_argument("--pairs", nargs="*", default=PAIRS)
    a3.add_argument("--start", default="2022-01-01")
    a3.add_argument("--end", default="2025-12-01")
    a3.add_argument("--show", type=int, default=8)
    a = ap.parse_args()
    {"pairs": cmd_pairs, "same": cmd_same, "zip": cmd_zip}[a.cmd](a)


if __name__ == "__main__":
    main()
