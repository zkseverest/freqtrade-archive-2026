#!/usr/bin/env python3
"""
ICI: сверка стенд ↔ freqtrade по сделкам узла (бриф §3 ступень 3: ΔN ≤ 3 %, Δpnl ≈ 0). Только стандартная библиотека.

    python3 analytics/runs/ici/ici_parity.py --zip backtest_results/ici/<tag>.zip --trades runs/ici/stand/trades_it1.csv \
        --node '<id узла>' [--pairs BTC,ZEC] [--from 2022-01-01] [--out runs/ici/ft/parity_<tag>.md]

Ключ сделки — (пара, время открытия). PnL freqtrade сравнивается без фандинга (profit_abs − funding_fees): фандинг стенд
не моделирует, он выводится отдельной строкой.
"""
from __future__ import annotations

import argparse
import csv
import json
import zipfile
from collections import Counter, defaultdict
from pathlib import Path
from typing import Dict, List, Tuple


def ft_trades(zip_path: str) -> List[Dict]:
    with zipfile.ZipFile(zip_path) as z:
        names = [n for n in z.namelist() if n.endswith(".json") and "meta" not in n and "config" not in n]
        data = json.loads(z.read(names[0]))
    out: List[Dict] = []
    for _name, s in data.get("strategy", {}).items():
        out.extend(s.get("trades", []))
    return out


def key(pair: str, t: str) -> Tuple[str, str]:
    return pair.split("/")[0], t[:16]


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--zip", required=True)
    ap.add_argument("--trades", required=True)
    ap.add_argument("--node", required=True)
    ap.add_argument("--pairs", default="")
    ap.add_argument("--from", dest="dfrom", default="2022-01-01")
    ap.add_argument("--to", dest="dto", default="2099-01-01")
    ap.add_argument("--out", default="")
    a = ap.parse_args()
    pairs = set(a.pairs.split(",")) if a.pairs else None
    st: Dict[Tuple[str, str], Dict] = {}
    with open(a.trades, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["node"] != a.node or (pairs and r["pair"] not in pairs):
                continue
            if not (a.dfrom <= r["entry_time"][:10] < a.dto):
                continue
            st[(r["pair"], r["entry_time"][:16])] = r
    ft: Dict[Tuple[str, str], Dict] = {}
    for t in ft_trades(a.zip):
        k = key(t["pair"], t["open_date"])
        if (pairs and k[0] not in pairs) or not (a.dfrom <= k[1][:10] < a.dto):
            continue
        ft[k] = t
    both = sorted(set(st) & set(ft))
    only_st, only_ft = sorted(set(st) - set(ft)), sorted(set(ft) - set(st))
    s_st = sum(float(st[k]["pnl"]) for k in st)
    s_ft = sum(float(ft[k]["profit_abs"]) for k in ft)
    s_fund = sum(float(ft[k].get("funding_fees") or 0.0) for k in ft)
    d = [(float(ft[k]["profit_abs"]) - float(ft[k].get("funding_fees") or 0.0)) - float(st[k]["pnl"]) for k in both]

    def norm(t: Dict) -> float:
        """PnL freqtrade без фандинга, приведённый к марже 100 (количество округляется биржей: шаг контракта)."""
        return (float(t["profit_abs"]) - float(t.get("funding_fees") or 0.0)) * 100.0 / float(t["stake_amount"])

    s_norm = sum(norm(ft[k]) for k in ft)
    dn_ = [norm(ft[k]) - float(st[k]["pnl"]) for k in both]
    d_open = max((abs(float(ft[k]["open_rate"]) / float(st[k]["entry"]) - 1) for k in both), default=0.0)
    d_close = [abs(float(ft[k]["close_rate"]) / float(st[k]["exit"]) - 1) for k in both]
    stake_dev = max((abs(float(ft[k]["stake_amount"]) / 100.0 - 1) for k in both), default=0.0)
    same_exit = sum(1 for k in both if ft[k]["close_date"][:16] == st[k]["exit_time"][:16])
    xr = Counter((st[k]["why"], ft[k]["exit_reason"]) for k in both)
    per_pair = defaultdict(lambda: [0, 0, 0.0, 0.0])
    for k in st:
        per_pair[k[0]][0] += 1
        per_pair[k[0]][2] += float(st[k]["pnl"])
    for k in ft:
        per_pair[k[0]][1] += 1
        per_pair[k[0]][3] += float(ft[k]["profit_abs"]) - float(ft[k].get("funding_fees") or 0.0)
    n_st, n_ft = len(st), len(ft)
    dn = (n_ft - n_st) / n_st * 100 if n_st else float("nan")
    md = [f"# ICI сверка стенд ↔ freqtrade: `{a.node}`\n",
          f"zip `{a.zip}`; пары {a.pairs or 'все'}; входы {a.dfrom} … {a.dto}\n",
          "| метрика | значение |", "|---|---|",
          f"| N стенд / freqtrade | {n_st} / {n_ft} (ΔN {dn:+.2f} %) |",
          f"| совпали по (пара, время входа) | {len(both)} (только стенд {len(only_st)}, только freqtrade {len(only_ft)}) |",
          f"| выход в тот же 2h-бар (из совпавших) | {same_exit} ({same_exit / max(len(both), 1) * 100:.1f} %) |",
          f"| Σ PnL стенд | {s_st:+.2f} |",
          f"| Σ PnL freqtrade (profit_abs) / без фандинга / фандинг | {s_ft:+.2f} / {s_ft - s_fund:+.2f} / {s_fund:+.2f} |",
          f"| Δ Σ (freqtrade без фандинга − стенд) | {s_ft - s_fund - s_st:+.2f} ({(s_ft - s_fund - s_st) / max(abs(s_st), 1e-9) * 100:+.1f} % от |Σ стенд|) |",
          f"| Δ по совпавшей сделке: средняя / max | {sum(d) / max(len(d), 1):+.4f} / {max((abs(x) for x in d), default=0):.4f} |",
          f"| фактическая маржа freqtrade: max отклонение от 100 (округление количества биржей) | {stake_dev * 100:.1f} % |",
          f"| Σ PnL freqtrade без фандинга, приведённый к марже 100 | {s_norm:+.2f} (Δ к стенду {s_norm - s_st:+.2f}; {(s_norm - s_st) / max(abs(s_st), 1e-9) * 100:+.1f} %) |",
          f"| Δ приведённого PnL по сделке: средняя / max | {sum(dn_) / max(len(dn_), 1):+.4f} / {max((abs(x) for x in dn_), default=0):.4f} |",
          f"| цена входа: max отн. отклонение; цена выхода: доля сделок с отклонением < 0.01 % | {d_open * 100:.4f} % · "
          f"{sum(1 for x in d_close if x < 1e-4) / max(len(d_close), 1) * 100:.1f} % |",
          "", "| причина: стенд → freqtrade | N |", "|---|---|"]
    md += [f"| {s} → {f} | {n} |" for (s, f), n in xr.most_common()]
    md += ["", "| пара | N стенд | N ft | Σ стенд | Σ ft без фандинга |", "|---|---|---|---|---|"]
    md += [f"| {p} | {v[0]} | {v[1]} | {v[2]:+.1f} | {v[3]:+.1f} |" for p, v in sorted(per_pair.items())]
    if only_st or only_ft:
        md += ["", "Первые расхождения (только стенд): " + ", ".join(f"{p} {t}" for p, t in only_st[:8]),
               "Первые расхождения (только freqtrade): " + ", ".join(f"{p} {t}" for p, t in only_ft[:8])]
    big = sorted(both, key=lambda k: -abs((float(ft[k]["profit_abs"]) - float(ft[k].get("funding_fees") or 0.0)) - float(st[k]["pnl"])))[:6]
    md += ["", "Наибольшие Δ по совпавшим сделкам (пара, вход: стенд выход/причина/PnL → ft выход/причина/PnL без фандинга):"]
    for k in big:
        s, f_ = st[k], ft[k]
        md.append(f"- {k[0]} {k[1]}: {s['exit_time'][:16]} {s['why']} {float(s['pnl']):+.2f} → {f_['close_date'][:16]} {f_['exit_reason']} "
                  f"{float(f_['profit_abs']) - float(f_.get('funding_fees') or 0.0):+.2f}")
    txt = "\n".join(md)
    if a.out:
        Path(a.out).write_text(txt, encoding="utf-8")
    print(txt)


if __name__ == "__main__":
    main()
