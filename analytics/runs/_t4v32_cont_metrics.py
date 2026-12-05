#!/usr/bin/env python3
"""
Бриф MACross2h_Pairs_Tier4 §14.2 (v3.2) — метрики непрерывных прогонов (`<cfg>_cont.zip`) в форме таблицы v2-3 журнала: факт / экв. USDT/год (IS 2024–2025),
средний стейк, PF по годам (ср · мин IS), DD закрытых сделок за весь период (USDT), годы Σ / PF / N (2026 — январь–сентябрь). Только stdlib.
Запуск (хост VPS-2, /root/freqtrade-ai): python3 analytics/runs/_t4v32_cont_metrics.py <cfg> [<cfg> …]
"""
from __future__ import annotations

import json
import sys
import zipfile
from datetime import datetime, timezone
from pathlib import Path

ZDIR = Path("/root/freqtrade-ai/backtest_results/m2h/m2h")
IS = (2024, 2025)
BY = "close"   # год сделки — по закрытию (по умолчанию) или по открытию (`--by-open`)


def trades(cfg: str) -> list[dict]:
    """Сделки непрерывного прогона: год закрытия, profit_abs, stake_amount, время закрытия (мс)."""
    with zipfile.ZipFile(ZDIR / f"{cfg}_cont.zip") as f:
        nm = [n for n in f.namelist() if n.endswith(".json") and "_config" not in n and "meta" not in n][0]
        d = json.loads(f.read(nm))
    out = []
    for s in d["strategy"].values():
        for t in s["trades"]:
            ts = int(t["open_timestamp"] if BY == "open" else t["close_timestamp"])
            out.append({"y": datetime.fromtimestamp(ts / 1000, tz=timezone.utc).year, "p": float(t["profit_abs"]),
                        "st": float(t["stake_amount"]), "ts": ts})
    return sorted(out, key=lambda x: x["ts"])


def pf(ps: list[float]) -> float:
    g, l = sum(x for x in ps if x > 0), -sum(x for x in ps if x < 0)
    return g / l if l > 0 else float("inf")


def main() -> None:
    global BY
    args = [a for a in sys.argv[1:] if a != "--by-open"]
    if "--by-open" in sys.argv:
        BY = "open"
    print("| конфиг | факт / экв. USDT/год (IS 2024–2025) | ср. стейк | PF ср · мин | DD (USDT) | 2024 | 2025 | 2026 янв–сен |")
    print("|---|---|---|---|---|---|---|---|")
    for cfg in args:
        T = trades(cfg)
        isT = [t for t in T if t["y"] in IS]
        s_is, st_is = sum(t["p"] for t in isT), sum(t["st"] for t in isT)
        n_yr = len(isT) / len(IS)
        eq = 100 * s_is / st_is * n_yr if st_is else float("nan")
        pfs = [pf([t["p"] for t in T if t["y"] == y]) for y in IS]
        eqc, peak, dd = 0.0, 0.0, 0.0
        for t in T:
            eqc += t["p"]
            peak = max(peak, eqc)
            dd = max(dd, peak - eqc)
        yrs = []
        for y in (2024, 2025, 2026):
            ps = [t["p"] for t in T if t["y"] == y]
            yrs.append(f"{sum(ps):+.0f} / {pf(ps):.2f} / {len(ps)}")
        print(f"| {cfg} | {s_is / len(IS):+.0f} / {eq:+.0f} | {st_is / max(len(isT), 1):.0f} | {sum(pfs) / len(pfs):.2f} · {min(pfs):.2f} | {dd:.0f} | " + " | ".join(yrs) + " |")


if __name__ == "__main__":
    main()
