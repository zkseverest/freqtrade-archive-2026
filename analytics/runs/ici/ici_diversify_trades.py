#!/usr/bin/env python3
"""
ICI — ступень 4 (журнал §3b шаг 1b): диверсификация финалистов с MACross (bot34 / bot35) и MR (K2·388 + ATR %, bot43 c1)
на РЕАЛЬНЫХ сделках freqtrade (со стопами и барьерами). PnL — по дате закрытия сделки (реализованный), USDT.

Метрики пары рядов (ICI, контрагент) и суммы: ρ дневного / недельного PnL; P(B<0) и P(B<0 | ICI<0); maxDD по реализованному
накопленному PnL: ICI, B, сумма и отношение DD_sum / (DD_A + DD_B); пик занятой маржи (по интервалам сделок, stake_amount ×
вес) и доход на достаточный капитал = Σ / год / (пик маржи + 2 × maxDD); конфликты по паре — пересечения во времени сделок
ICI и контрагента в одной паре в разные стороны (число пар сделок, часы пересечения).

    python3 analytics/runs/ici/ici_diversify_trades.py --ici B2=backtest_results/ici/f_b2_36.zip,B1=backtest_results/ici/f_b1_36.zip \
        --m2h runs/ici/ref/m2h --mr runs/ici/ref/mr --out runs/ici/ft/diversify.md
"""
from __future__ import annotations

import argparse
import json
import zipfile
from datetime import datetime
from pathlib import Path
from typing import Dict, List

import numpy as np
import pandas as pd

BOT34 = {"v2l_bnb_wa": 0.816, "v2l_dash_wa": 0.45, "v2l_iota_atr20": 1.123, "v2l_xlm_time": 1.189, "v2l_eth_dq75": 1.632, "v2l_ltc_i035m20": 0.79}
BOT35 = {k: 1.0 for k in ["v2b_dash_prev", "v2b_iota_r1", "v2b_avax_r1", "v2b_ltc_r2", "v2b_dot_r1", "v2b_xlm_prev", "v2b_bnb_r2", "v2b_sol_prev", "v2b_1inch_r1"]}
YEARS = [2022, 2023, 2024, 2025, 2026]
PERIODS = {"IS 2022–2025": ("2022-01-01", "2025-12-31", 4.0), "2026 (янв–сен)": ("2026-01-01", "2026-09-29", 0.75)}


def ts(s: str) -> datetime:
    return datetime.fromisoformat(s.replace("Z", "+00:00")).replace(tzinfo=None)


def trades_zip(zp: Path, mult: float = 1.0, year: int | None = None) -> List[Dict]:
    """Сделки zip freqtrade: пара, сторона, открытие, закрытие, PnL × вес, маржа × вес."""
    z = zipfile.ZipFile(zp)
    n = next(x for x in z.namelist() if x.endswith(".json") and "_config" not in x and "meta" not in x)
    st = next(iter(json.loads(z.read(n))["strategy"].values()))
    out = []
    for t in st["trades"]:
        o = ts(t["open_date"])
        if year is not None and o.year != year:
            continue
        out.append({"p": t["pair"].split("/")[0], "short": bool(t.get("is_short")), "o": o, "c": ts(t["close_date"]),
                    "pnl": float(t["profit_abs"]) * mult, "m": float(t.get("stake_amount") or 100.0) * mult})
    return out


def load_m2h(d: Path, spec: Dict[str, float]) -> List[Dict]:
    out: List[Dict] = []
    for cfg, mult in spec.items():
        for y in YEARS:
            f = d / f"{cfg}_{y}.zip"
            if f.exists():
                out += trades_zip(f, mult, y)
    return out


def daily(tr: List[Dict], cal: pd.DatetimeIndex) -> np.ndarray:
    s = pd.Series([t["pnl"] for t in tr], index=pd.to_datetime([t["c"] for t in tr]).normalize()) if tr else pd.Series(dtype=float)
    return s.groupby(level=0).sum().reindex(cal, fill_value=0.0).to_numpy()


def peak_margin(tr: List[Dict], d0: str, d1: str) -> float:
    """Пик суммарной занятой маржи по интервалам сделок (события открытия / закрытия)."""
    ev = []
    for t in tr:
        if t["c"] < pd.Timestamp(d0) or t["o"] > pd.Timestamp(d1) + pd.Timedelta(days=1):
            continue
        ev += [(t["o"], 1, t["m"]), (t["c"], 0, -t["m"])]
    ev.sort(key=lambda x: (x[0], x[1]))                       # закрытия раньше открытий в тот же момент
    cur = pk = 0.0
    for _, _, dm in ev:
        cur += dm
        pk = max(pk, cur)
    return pk


def maxdd(x: np.ndarray) -> float:
    e = np.cumsum(x)
    return float((np.maximum.accumulate(np.maximum(e, 0.0)) - e).max()) if len(e) else 0.0


def conflicts(a: List[Dict], b: List[Dict], d0: str, d1: str) -> tuple[int, float]:
    """Пересечения во времени сделок a и b в одной паре в противоположные стороны: (число пар сделок, часы)."""
    n, hrs = 0, 0.0
    lo, hi = pd.Timestamp(d0), pd.Timestamp(d1) + pd.Timedelta(days=1)
    by_pair: Dict[str, List[Dict]] = {}
    for t in b:
        by_pair.setdefault(t["p"], []).append(t)
    for t in a:
        if not (lo <= t["o"] < hi):
            continue
        for u in by_pair.get(t["p"], []):
            if u["short"] == t["short"]:
                continue
            ov = (min(t["c"], u["c"]) - max(t["o"], u["o"])).total_seconds() / 3600
            if ov > 0:
                n += 1
                hrs += ov
    return n, hrs


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--ici", required=True, help="метка=zip через запятую")
    ap.add_argument("--m2h", required=True)
    ap.add_argument("--mr", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--ref", default="", help="доп. контрагенты метка=zip через запятую (Extrema цикл 3: F3 цикла 2)")
    a = ap.parse_args()
    m2h, mr = Path(a.m2h), Path(a.mr)
    refs = {
        "bot34 (MACross 2h)": load_m2h(m2h, BOT34),
        "bot35 (MACross 2h)": load_m2h(m2h, BOT35),
        "MR K2·388+ATR%": trades_zip(mr / "v3fin_k2x3_atrpf04.zip"),
        "MR bot43 c1": sum((trades_zip(mr / f"s3fin_c1_p{i}.zip") for i in (1, 2, 3)), []),
    }
    if a.ref:
        refs.update({lab: trades_zip(Path(z)) for lab, z in (x.split("=") for x in a.ref.split(","))})
    icis = {lab: trades_zip(Path(z)) for lab, z in (x.split("=") for x in a.ici.split(","))}
    md = ["# ICI ступень 4 — диверсификация финалистов на сделках freqtrade (PnL по дате закрытия, USDT; стейк 100 × 3 у ICI)\n",
          "ρ — Пирсон дневного / недельного PnL; P(B<0 | ICI<0) против базовой P(B<0); DD — maxDD накопленного реализованного PnL; "
          "капитал = пик занятой маржи + 2 × DD; доход/кап — Σ за год / капитал; конфликты — пересечения сделок в одной паре в разные стороны.\n"]
    for per, (d0, d1, yrs) in PERIODS.items():
        cal = pd.date_range(d0, d1, freq="D")
        md.append(f"## {per}\n")
        md.append("| ICI | контрагент | Σ ICI | Σ B | ρ день | ρ неделя | P(B<0) | P(B<0 \\| ICI<0) | DD ICI | DD B | DD сумма | DD_sum/(DD_A+DD_B) | "
                  "доход/кап ICI · B · сумма | конфликты (пар сделок · часов) |")
        md.append("|---|---|---|---|---|---|---|---|---|---|---|---|---|---|")
        for lab, ti in icis.items():
            A = daily(ti, cal)
            capA = peak_margin(ti, d0, d1) + 2 * maxdd(A)
            combos = list(refs.items()) + [("bot35 + MR K2·388", refs["bot35 (MACross 2h)"] + refs["MR K2·388+ATR%"]),
                                           ("bot34 + MR K2·388", refs["bot34 (MACross 2h)"] + refs["MR K2·388+ATR%"])]
            for name, tb in combos:
                B = daily(tb, cal)
                wk = pd.DataFrame({"a": A, "b": B}, index=cal).resample("W").sum()
                rho_d = float(np.corrcoef(A, B)[0, 1]) if A.std() > 0 and B.std() > 0 else float("nan")
                ddA, ddB, ddS = maxdd(A), maxdd(B), maxdd(A + B)
                capB = peak_margin(tb, d0, d1) + 2 * ddB
                capS = peak_margin(ti + tb, d0, d1) + 2 * ddS
                rA, rB, rS = A.sum() / yrs / capA, B.sum() / yrs / capB if capB > 0 else np.nan, (A.sum() + B.sum()) / yrs / capS
                nc, hc = conflicts(ti, tb, d0, d1)
                md.append(f"| {lab} | {name} | {A.sum():+.0f} | {B.sum():+.0f} | {rho_d:+.2f} | {wk['a'].corr(wk['b']):+.2f} | {(B < 0).mean():.2f} | "
                          f"{((A < 0) & (B < 0)).sum() / max(1, (A < 0).sum()):.2f} | {ddA:.0f} | {ddB:.0f} | {ddS:.0f} | {ddS / max(1e-9, ddA + ddB):.2f} | "
                          f"{100 * rA:+.0f} % · {100 * rB:+.0f} % · {100 * rS:+.0f} % | {nc} · {hc:.0f} |")
        md.append("")
    Path(a.out).write_text("\n".join(md), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
