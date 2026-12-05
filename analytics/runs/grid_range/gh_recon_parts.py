"""
Grid 1h / 4h, часть 1, блок P — P6: сверка стенд (slip 0, вариант с паузой) ↔ freqtrade, прогон которого поделён по времени на части в «тихие» моменты
(`gh_quiet.py`). От части k в сверку идут входы ≤ границы k (часть k + 1 начинает входы с границы, `trade_from`). Логика сверки — как `gh_recon.py`
(правило брифа: N ±3 %, Σ совпавших ±5 %, стоп-исход ≥ 99 %), плюс метрики freqtrade по склейке частей (PF по годам, USDT/год, maxDD, пик маржи, доход на K2, 2026)
и разбор расхождений по месяцам.
    python analytics/runs/grid_range/gh_recon_parts.py --stand h_15_ft0 --node 2 --zips a.zip b.zip c.zip --bounds 2023-08-01 2025-03-03 --out out/h_15/recon_P6
"""
from __future__ import annotations

import argparse
import os
from typing import List

import pandas as pd

from analytics.runs.grid_range.gh_report import FIRST_YEAR, P10, P26
from analytics.runs.grid_range.gt_report import node_metrics, zip_trades as zip_trades_std
from analytics.runs.grid_range.gt_reg_compare import zip_trades

BASE = "/home/dev/trade/analytics/runs/grid_range"
ROOT = "/home/dev/trade"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stand", required=True)
    ap.add_argument("--node", type=int, required=True)
    ap.add_argument("--zips", nargs="+", required=True)
    ap.add_argument("--bounds", nargs="*", default=[])
    ap.add_argument("--start", default="2022-01-01")
    ap.add_argument("--end", default="2026-10-01")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    pairs = P10 + P26
    bnd = [pd.Timestamp(b, tz="UTC") for b in a.bounds]
    if len(bnd) != len(a.zips) - 1:
        raise SystemExit("границ должно быть на одну меньше, чем частей")
    parts, parts_std = [], []
    for k, zp in enumerate(a.zips):
        z = zip_trades(os.path.join(ROOT, zp))
        zs = zip_trades_std(os.path.join(ROOT, zp), pairs)
        lo = bnd[k - 1] if k > 0 else None
        hi = bnd[k] if k < len(bnd) else None
        for d in (z, zs):
            d["open"] = pd.to_datetime(d["open"], utc=True)
        sel = (z["open"] > lo if lo is not None else True) & (z["open"] <= hi if hi is not None else True)
        sel_s = (zs["open"] > lo if lo is not None else True) & (zs["open"] <= hi if hi is not None else True)
        parts.append(z[sel])
        parts_std.append(zs[sel_s])
        print(f"часть {k}: {os.path.basename(zp)} — сделок {len(z)}, в сверку {int(sel.sum()) if not isinstance(sel, bool) else len(z)}")
    zt = pd.concat(parts, ignore_index=True)
    zt = zt[zt["pair"].isin(pairs)].copy()
    hi = pd.Timestamp(a.end, tz="UTC")
    lo = zt["pair"].map(lambda p: pd.Timestamp(f"{max(int(a.start[:4]), FIRST_YEAR.get(p, 0))}-01-01", tz="UTC"))
    out_win = zt[zt["open"] < lo]
    zt = zt[(zt["open"] >= lo) & (zt["open"] < hi)]
    st = pd.read_feather(os.path.join(BASE, "out", a.stand, "trades.feather"))
    st = st[(st["node"] == a.node) & st["pair"].isin(pairs)].copy()
    st["open"] = pd.to_datetime(st["open"], utc=True)
    st["close"] = st["open"] + pd.to_timedelta(st["dur_h"], unit="h")
    lo_s = st["pair"].map(lambda p: pd.Timestamp(f"{max(int(a.start[:4]), FIRST_YEAR.get(p, 0))}-01-01", tz="UTC"))
    st = st[(st["open"] >= lo_s) & (st["open"] < hi)]
    m = st.merge(zt, on=["pair", "open", "side"], how="outer", suffixes=("_st", "_ft"), indicator=True)
    both = m[m["_merge"] == "both"]
    only_ft = m[m["_merge"] == "right_only"]
    only_st = m[m["_merge"] == "left_only"]
    s_st, s_ft = float(both["pnl_st"].sum()), float(both["pnl_ft"].sum())
    dN = 100 * (len(st) - len(zt)) / max(len(zt), 1)
    dS = 100 * (s_st - s_ft) / abs(s_ft) if s_ft else float("nan")
    stop_ok = 100 * float(((both["reason_st"].astype(str) == "stop") == both["reason_ft"].astype(str).str.contains("stop")).mean()) if len(both) else float("nan")
    d = (both["pnl_st"] - both["pnl_ft"]).abs()
    ok = abs(dN) <= 3 and abs(dS) <= 5 and stop_ok >= 99
    L: List[str] = ["# P6: сверка стенд (slip 0) ↔ freqtrade со StoplossGuard (части по времени), 1h F1а 36 пар", "",
                    f"Стенд: `{a.stand}` узел {a.node}. Части freqtrade: {', '.join(os.path.basename(z) for z in a.zips)}; границы {', '.join(a.bounds)}. "
                    f"Окно входа — с 01.01 первого года стенда по {a.end}. Правило: N ±3 %, Σ ±5 %, стоп-исход ≥ 99 %.", "",
                    "| сделок стенд / freqtrade | ΔN | вход совпал | только freqtrade | только стенд | Σ совпавших стенд / freqtrade | ΔΣ | стоп-исход | медиана / p95 \\|Δ\\| | вне окна стенда | вердикт |",
                    "|---|---:|---|---:|---:|---|---:|---:|---|---|---|",
                    f"| {len(st)} / {len(zt)} | {dN:+.1f} % | {len(both)} ({100 * len(both) / max(len(zt), 1):.1f} %) | {len(only_ft)} | {len(only_st)} | "
                    f"{s_st:.0f} / {s_ft:.0f} | {dS:+.1f} % | {stop_ok:.1f} % | {d.median():.2f} / {d.quantile(0.95):.2f} | {len(out_win)} / {out_win['pnl'].sum():+.0f} | "
                    f"{'✓' if ok else '✗'} |", ""]
    # расхождения по месяцам
    mm = pd.concat([only_ft.assign(src="только freqtrade"), only_st.assign(src="только стенд")])
    if len(mm):
        g = mm.groupby([mm["open"].dt.strftime("%Y-%m"), "src"]).size().unstack(fill_value=0)
        L += ["Расхождения по месяцам входа (сделок):", "", "```", g.to_string(), "```", ""]
    # метрики freqtrade по склейке частей
    zs = pd.concat(parts_std, ignore_index=True)
    lo_z = zs["pair"].map(lambda p: pd.Timestamp(f"{max(int(a.start[:4]), FIRST_YEAR.get(p, 0))}-01-01", tz="UTC"))
    zs = zs[zs["open"] >= lo_z]
    is_ = zs[zs["year"].between(2022, 2025)]
    mt = node_metrics(is_)
    y26 = zs[zs["year"] == 2026]
    L += ["Freqtrade (склейка частей, IS 2022–2025): PF " + " / ".join(f"{mt[f'PF{y}']:.2f}" for y in (2022, 2023, 2024, 2025)) +
          f", USDT/год {mt['usdt_y']:+.0f}, N/год {mt['N_y']:.0f}, maxDD {mt['DD']:.0f}, пик маржи {mt['mrg_pk']:.0f}, K2 {mt['K2']:.0f}, доход на K2 {mt['ret_K2']:.1f} %, "
          f"гейт M {'✓' if mt['gateM'] else '✗'}; 2026 Σ {y26['pnl'].sum():+.0f} (N {len(y26)})"]
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out + ".md", "w").write("\n".join(L) + "\n")
    print("\n".join(L))


if __name__ == "__main__":
    main()
