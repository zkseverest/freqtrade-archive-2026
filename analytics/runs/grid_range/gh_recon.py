"""
Grid 1h / 4h, часть 1 (фабрика Grid_1h4h_P1, блок 4, бриф §3 «Сверка»): стенд slip 0 ↔ freqtrade по сделкам на 36 парах — компактно, одна строка на финалиста.
Окно входа пары — с 01.01 её первого года стенда (FIRST_YEAR: ARPA / OP 2023, SUI 2024, TAO / POL 2025) до --end; молодые пары у freqtrade
торгуют и раньше (данные есть) — эти сделки вне сверки и считаются отдельно («вне окна стенда»).
Правило: N ±3 %, Σ по совпавшим ±5 %, стоп-исход (стенд stop ⇔ freqtrade *stop*) ≥ 99 %.
    python analytics/runs/grid_range/gh_recon.py --jobs "F1а=h_5r1:0:backtest_results/grid_1h4h/gh_F1a.zip" ... --end 2026-10-01 --out out/h_5/recon
"""
from __future__ import annotations

import argparse
import os
from typing import Dict, List

import pandas as pd

from analytics.runs.grid_range.gh_report import FIRST_YEAR, P10, P26
from analytics.runs.grid_range.gt_reg_compare import zip_trades

BASE = "/home/dev/trade/analytics/runs/grid_range"
ROOT = "/home/dev/trade"


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--jobs", nargs="+", required=True, help="метка=тег стенда:узел:путь zip (от /home/dev/trade)")
    ap.add_argument("--start", default="2022-01-01")
    ap.add_argument("--end", default="2026-10-01")
    ap.add_argument("--out", required=True)
    a = ap.parse_args()
    pairs = P10 + P26
    hi = pd.Timestamp(a.end, tz="UTC")
    L: List[str] = ["# Сверка стенд (slip 0) ↔ freqtrade, 36 пар (Grid 1h / 4h, часть 1, блок 4)", "",
                    f"Окно входа пары: с 01.01 первого года стенда (молодые пары — FIRST_YEAR) по {a.end}. Правило: N ±3 %, Σ ±5 %, стоп-исход ≥ 99 %.", "",
                    "| финалист | сделок стенд / freqtrade | ΔN | вход совпал (% от freqtrade) | только freqtrade (пара занята / прочее) | только стенд | Σ совпавших стенд / freqtrade | ΔΣ | "
                    "стоп-исход совпал | медиана / p95 \\|Δ\\| | freqtrade вне окна стенда: N / Σ | вердикт |",
                    "|---|---|---:|---|---|---:|---|---:|---:|---|---|---|"]
    rows: List[Dict] = []
    for job in a.jobs:
        lab, rest = job.split("=", 1)
        tag, k, zp = rest.split(":", 2)
        st = pd.read_feather(os.path.join(BASE, "out", tag, "trades.feather"))
        st = st[(st["node"] == int(k)) & st["pair"].isin(pairs)].copy()
        st["open"] = pd.to_datetime(st["open"], utc=True)
        st["close"] = st["open"] + pd.to_timedelta(st["dur_h"], unit="h")
        zt = zip_trades(os.path.join(ROOT, zp))
        zt = zt[zt["pair"].isin(pairs)].copy()
        lo = zt["pair"].map(lambda p: pd.Timestamp(f"{max(int(a.start[:4]), FIRST_YEAR.get(p, 0))}-01-01", tz="UTC"))
        out_win = zt[zt["open"] < lo]
        zt = zt[(zt["open"] >= lo) & (zt["open"] < hi)]
        lo_s = st["pair"].map(lambda p: pd.Timestamp(f"{max(int(a.start[:4]), FIRST_YEAR.get(p, 0))}-01-01", tz="UTC"))
        st = st[(st["open"] >= lo_s) & (st["open"] < hi)]
        m = st.merge(zt, on=["pair", "open", "side"], how="outer", suffixes=("_st", "_ft"), indicator=True)
        both = m[m["_merge"] == "both"].copy()
        only_ft = m[m["_merge"] == "right_only"]
        only_st = m[m["_merge"] == "left_only"]

        def busy(row: pd.Series, other: pd.DataFrame) -> bool:
            o = other[(other["pair"] == row["pair"]) & (other["open"] < row["open"]) & (other["close"] > row["open"])]
            return len(o) > 0

        ft_busy = sum(busy(r, st) for _, r in only_ft.iterrows())
        d = (both["pnl_st"] - both["pnl_ft"]).abs()
        s_st, s_ft = float(both["pnl_st"].sum()), float(both["pnl_ft"].sum())
        dN = 100 * (len(st) - len(zt)) / max(len(zt), 1)
        dS = 100 * (s_st - s_ft) / abs(s_ft) if s_ft else float("nan")
        stop_ok = 100 * float(((both["reason_st"].astype(str) == "stop") == both["reason_ft"].astype(str).str.contains("stop")).mean()) if len(both) else float("nan")
        ok = abs(dN) <= 3 and abs(dS) <= 5 and stop_ok >= 99
        L.append(f"| {lab} | {len(st)} / {len(zt)} | {dN:+.1f} % | {len(both)} ({100 * len(both) / max(len(zt), 1):.1f} %) | {len(only_ft)} ({ft_busy} / {len(only_ft) - ft_busy}) | "
                 f"{len(only_st)} | {s_st:.0f} / {s_ft:.0f} | {dS:+.1f} % | {stop_ok:.1f} % | {d.median():.2f} / {d.quantile(0.95):.2f} | "
                 f"{len(out_win)} / {out_win['pnl'].sum():+.0f} | {'✓' if ok else '✗'} |")
        rows.append({"label": lab, "N_st": len(st), "N_ft": len(zt), "matched": len(both), "dN": dN, "dS": dS, "stop_ok": stop_ok, "ok": ok,
                     "out_win_N": len(out_win), "out_win_S": float(out_win["pnl"].sum())})
    out = os.path.join(BASE, a.out)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out + ".md", "w").write("\n".join(L) + "\n")
    pd.DataFrame(rows).to_csv(out + ".csv", index=False)
    print("\n".join(L))


if __name__ == "__main__":
    main()
