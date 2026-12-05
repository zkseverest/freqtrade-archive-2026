#!/usr/bin/env python3
"""
Extrema_Swing x4: сверка стенд ↔ freqtrade по сделкам узла (бриф §4: ΔN ≤ 3 %, Σ ±5 %), как `analytics/runs/ici/ici_parity.py`.

    python3 analytics/runs/extrema/xs_parity.py --zip backtest_results/extrema/<tag>.zip --trades runs/extrema/stand/x4/trades_x4s.parquet \
        --node '<строка узла>' [--pairs BTC,ZEC] [--from 2022-01-01] --out runs/extrema/ft/parity_<tag>.md

Ключ сделки — (пара, время открытия). PnL freqtrade сравнивается без фандинга (profit_abs − funding_fees) и приведённым к марже 100
(количество округляется шагом контракта биржи); фандинг — отдельной строкой.
"""
from __future__ import annotations

import argparse
import json
import zipfile
from collections import Counter
from pathlib import Path
from typing import Dict, List

import pandas as pd

WHY = {0: "stop", 1: "take", 2: "rule", 3: "barrier", 4: "eod", 5: "trail"}


def ft_trades(zip_path: str) -> List[Dict]:
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if n.endswith(".json") and "meta" not in n and "config" not in n]
        data = json.loads(z.read(names[0]))
    out: List[Dict] = []
    for _name, s in data.get("strategy", {}).items():
        out.extend(s.get("trades", []))
    return out


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True)
    ap.add_argument("--trades", required=True)
    ap.add_argument("--node", required=True)
    ap.add_argument("--pairs", default="")
    ap.add_argument("--from", dest="dfrom", default="2022-01-01")
    ap.add_argument("--to", dest="dto", default="2099-01-01")
    ap.add_argument("--out", required=True)
    ap.add_argument("--raw", action="store_true", help="сайзинг: PnL freqtrade без приведения к марже 100")
    a = ap.parse_args()
    pairs = set(a.pairs.split(",")) if a.pairs else None
    st = pd.read_parquet(a.trades)
    st = st[st["node"] == a.node].copy()
    st["et"] = pd.to_datetime(st["entry_time"], utc=True).dt.strftime("%Y-%m-%d %H:%M")
    st["xt"] = pd.to_datetime(st["exit_time"], utc=True).dt.strftime("%Y-%m-%d %H:%M")
    if pairs:
        st = st[st["pair"].isin(pairs)]
    st = st[(st["et"] >= a.dfrom) & (st["et"] < a.dto)]
    S = {(r.pair, r.et): r for r in st.itertuples()}
    F: Dict = {}
    for t in ft_trades(a.zip):
        k = (t["pair"].split("/")[0], t["open_date"][:16])
        if (pairs and k[0] not in pairs) or not (a.dfrom <= k[1][:10] < a.dto):
            continue
        F[k] = t
    both = sorted(set(S) & set(F))
    only_s, only_f = sorted(set(S) - set(F)), sorted(set(F) - set(S))

    def raw(t: Dict) -> float:
        return float(t["profit_abs"]) - float(t.get("funding_fees") or 0.0)

    def norm(t: Dict) -> float:
        # цикл 5 (e6): узлы с сайзингом — стенд уже с множителем стейка, сравнивается сырой PnL (--raw)
        return raw(t) if a.raw else raw(t) * 100.0 / float(t["stake_amount"])

    s_st = float(st["pnl"].sum())
    s_raw = sum(raw(F[k]) for k in F)
    s_norm = sum(norm(F[k]) for k in F)
    s_fund = sum(float(F[k].get("funding_fees") or 0.0) for k in F)
    d_norm = [norm(F[k]) - float(S[k].pnl) for k in both]
    d_open = max((abs(float(F[k]["open_rate"]) / float(S[k].entry) - 1) for k in both), default=0.0)
    same_exit = sum(1 for k in both if F[k]["close_date"][:16] == S[k].xt)
    same_px = sum(1 for k in both if abs(float(F[k]["close_rate"]) / float(S[k].exit) - 1) < 1e-4)
    xr = Counter((WHY.get(int(S[k].why), str(S[k].why)), F[k]["exit_reason"]) for k in both)
    n_s, n_f = len(S), len(F)
    dn = (n_f - n_s) / max(n_s, 1)
    ds = (s_norm - s_st) / abs(s_st) if s_st else float("nan")
    rep = {"n_stand": n_s, "n_ft": n_f, "dN": dn, "matched": len(both), "only_stand": len(only_s), "only_ft": len(only_f),
           "sum_stand": s_st, "sum_ft_raw_nofund": s_raw, "sum_ft_norm100_nofund": s_norm, "funding": s_fund, "dSum_norm": ds,
           "max_open_rate_dev": d_open, "same_exit_time": same_exit, "same_exit_price": same_px,
           "mean_abs_d_per_trade": (sum(abs(x) for x in d_norm) / len(d_norm)) if d_norm else 0.0,
           "pass": bool(abs(dn) <= 0.03 and abs(ds) <= 0.05)}
    md = [f"# Сверка стенд ↔ freqtrade: `{a.node}` ({', '.join(sorted(pairs)) if pairs else '36 пар'}, входы {a.dfrom} … {a.dto})\n",
          "| метрика | значение |", "|---|---|",
          f"| N стенд / freqtrade | {n_s} / {n_f} (ΔN {100 * dn:+.2f} %), совпали {len(both)}; только стенд {len(only_s)}, только freqtrade {len(only_f)} |",
          f"| Σ стенд · freqtrade без фандинга (сырой) · приведённый к марже 100 | {s_st:+.2f} · {s_raw:+.2f} · {s_norm:+.2f} (Δ {100 * ds:+.2f} %) |",
          f"| фандинг freqtrade | {s_fund:+.2f} |",
          f"| цена входа (max откл.) · время выхода совпало · цена выхода совпала (< 0.01 %) | {100 * d_open:.4f} % · {same_exit} / {len(both)} · {same_px} / {len(both)} |",
          f"| средний |Δ| на сделку (приведённый) | {rep['mean_abs_d_per_trade']:.3f} USDT |",
          f"| причины стенд → freqtrade | " + ", ".join(f"{s} → {f} {n}" for (s, f), n in xr.most_common()) + " |",
          f"| вердикт (ΔN ≤ 3 %, Σ ±5 %) | {'✅' if rep['pass'] else '✗'} |"]
    # знаковая Δ (приведённый freqtrade − стенд) по паре причин и Σ несовпавших сделок — где копится расхождение
    dr: Dict = {}
    for k in both:
        kk = (WHY.get(int(S[k].why), str(S[k].why)), F[k]["exit_reason"])
        dr.setdefault(kk, [0, 0.0])
        dr[kk][0] += 1
        dr[kk][1] += norm(F[k]) - float(S[k].pnl)
    md.append("| Δ по причинам (N · Σ Δ USDT) | " + ", ".join(f"{s} → {f}: {v[0]} · {v[1]:+.2f}" for (s, f), v in
                                                       sorted(dr.items(), key=lambda x: -abs(x[1][1]))) + " |")
    md.append(f"| Σ несовпавших: только стенд · только freqtrade (приведённый) | {sum(float(S[k].pnl) for k in only_s):+.2f} · "
              f"{sum(norm(F[k]) for k in only_f):+.2f} |")
    md.append(f"| Δ Σ на сделку стенда (приведённый) | {(s_norm - s_st) / max(n_s, 1):+.3f} USDT |")
    if only_s or only_f:
        md.append("\nПримеры несовпавших: стенд " + ", ".join(f"{p} {t}" for p, t in only_s[:8]) + "; freqtrade " +
                  ", ".join(f"{p} {t}" for p, t in only_f[:8]))
    Path(a.out).write_text("\n".join(md) + "\n", encoding="utf-8")
    Path(a.out).with_suffix(".json").write_text(json.dumps(rep, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
