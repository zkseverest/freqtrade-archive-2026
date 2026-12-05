#!/usr/bin/env python3
"""
Эшелон 3 MACross-2h — сводка AUC голов фазы 0 (`analytics/runs/m2h/t3/p0/auc.csv`, 14.10.2026): пара × голова → AUC_stop по годам 2022–2026 и среднее IS 2022–2025,
ρ предсказания с собственной меткой (rho_own) и с R сделки (rho_R) — средние IS. Только stdlib.
ЗАПУСК (хост VPS-2, /root/freqtrade-ai): python3 analytics/runs/_m2h_t3_auc_pivot.py [auc.csv]
"""
from __future__ import annotations

import csv
import sys
from collections import defaultdict

PAIRS = ("BTC", "BNB", "ETH", "XRP", "XLM", "LINK", "ATOM", "1INCH", "1000SHIB", "TRX", "XMR")
IS = ("2022", "2023", "2024", "2025")


def main() -> None:
    path = sys.argv[1] if len(sys.argv) > 1 else "analytics/runs/m2h/t3/p0/auc.csv"
    d: dict[tuple[str, str], dict[str, dict]] = defaultdict(dict)
    for r in csv.DictReader(open(path)):
        d[(r["pair"], f"{r['head']} H{r['H']}")][r["year"]] = r
    heads = sorted({h for _, h in d})
    print("AUC_stop по годам (вне обучения, непрерывный walk-forward, каденция 30) · среднее IS 2022–25 · ρ своей метки / ρ с R (ср. IS)\n")
    print("| пара | голова | 2022 | 2023 | 2024 | 2025 | 2026 | AUC ср IS | AUC мин IS | ρ своей метки | ρ с R |")
    print("|---|---|---|---|---|---|---|---|---|---|---|")
    f = lambda x: float(x) if x not in ("", None) else float("nan")
    for p in PAIRS:
        for h in heads:
            ys = d.get((p, h))
            if not ys:
                continue
            a = {y: f(ys[y]["AUC_stop"]) for y in ys}
            ai = [a[y] for y in IS if y in a and a[y] == a[y]]
            ro = [f(ys[y]["rho_own"]) for y in IS if y in ys]
            rr = [f(ys[y]["rho_R"]) for y in IS if y in ys]
            cells = [f"{a[y]:.3f}" if y in a and a[y] == a[y] else "—" for y in IS + ("2026",)]
            m = sum(ai) / len(ai) if ai else float("nan")
            print(f"| {p} | {h} | " + " | ".join(cells) + f" | {m:.3f} | {min(ai) if ai else float('nan'):.3f} | "
                  f"{sum(ro) / len(ro):+.3f} | {sum(rr) / len(rr):+.3f} |")


if __name__ == "__main__":
    main()
