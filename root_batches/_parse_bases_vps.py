"""
Разбор базовых (без ML) прогонов на VPS-2 — чистый python (на хосте VPS нет pandas).

Для каждого лога runs/<батч>/<name>.txt: метка экспорта (dumping json) → zip в
backtest_results → сделки → пер-годовые N / профит / PF / WR / maxDD (по кумулятивной
кривой сделок) + теги выходов + число цепочек «выход+вход на одном баре» (контроль запрета).

Запуск (на VPS-2): python3 _parse_bases_vps.py <батч>   → JSON в stdout
"""
from __future__ import annotations

import json
import re
import sys
import zipfile
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

B = Path("/root/freqtrade-ai")


def floor4h(ts: str) -> datetime:
    """Начало 4h-бара для ISO-метки."""
    dt = datetime.fromisoformat(ts.replace("Z", "+00:00")).astimezone(timezone.utc)
    return dt.replace(hour=dt.hour // 4 * 4, minute=0, second=0, microsecond=0)


def parse_one(log: Path) -> dict | None:
    """Метрики одного прогона из его экспорта."""
    m = re.search(r"backtest-result-[0-9_-]+", log.read_text(errors="ignore"))
    if not m:
        return None
    stamp = m.group(0)
    zp = B / "backtest_results" / f"{stamp}.zip"
    if not zp.exists():
        return {"stamp": stamp, "error": "zip нет"}
    with zipfile.ZipFile(zp) as z:
        res = [n for n in z.namelist() if n.endswith(".json") and "_config" not in n][0]
        trades = next(iter(json.loads(z.read(res))["strategy"].values()))["trades"]
    trades.sort(key=lambda t: t["open_date"])
    years: dict[int, dict] = defaultdict(lambda: {"n": 0, "profit": 0.0, "wins": 0.0,
                                                  "losses": 0.0, "eq": 0.0, "peak": 0.0, "dd": 0.0,
                                                  "nwin": 0})
    tags: dict[str, list] = defaultdict(lambda: [0, 0.0])
    chains = 0
    for a, b in zip(trades, trades[1:]):
        if floor4h(b["open_date"]) == floor4h(a["close_date"]):
            chains += 1
    for t in sorted(trades, key=lambda t: t["close_date"]):
        y = int(t["close_date"][:4]); p = float(t["profit_abs"])
        Y = years[y]
        Y["n"] += 1; Y["profit"] += p
        if p > 0:
            Y["wins"] += p; Y["nwin"] += 1
        else:
            Y["losses"] += p
        Y["eq"] += p; Y["peak"] = max(Y["peak"], Y["eq"]); Y["dd"] = min(Y["dd"], Y["eq"] - Y["peak"])
        tags[t.get("exit_reason", "?")][0] += 1
        tags[t.get("exit_reason", "?")][1] += p
    out_years = {}
    for y, Y in sorted(years.items()):
        pf = Y["wins"] / abs(Y["losses"]) if Y["losses"] else float("inf")
        out_years[y] = {"n": Y["n"], "profit": round(Y["profit"], 1), "pf": round(pf, 2),
                        "wr": round(100 * Y["nwin"] / Y["n"], 1), "maxdd": round(Y["dd"], 1)}
    return {"stamp": stamp, "n": len(trades), "total": round(sum(float(t["profit_abs"]) for t in trades), 1),
            "chains": chains, "years": out_years,
            "tags": {k: [v[0], round(v[1], 1)] for k, v in tags.items()}}


def main() -> None:
    batch = sys.argv[1]
    result = {}
    for log in sorted((B / "runs" / batch).glob("*.txt")):
        r = parse_one(log)
        if r:
            result[log.stem] = r
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main()
