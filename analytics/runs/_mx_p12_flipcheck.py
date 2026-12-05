#!/usr/bin/env python3
"""
MLExit v4, фаза 12в — проверка механики переворота по zip (дымовой прогон и приёмка батча).

Для каждого zip: причины выхода; для выходов `xc_flip` / `xc_flip_p` — открыта ли сделка в обратную сторону в ТОТ ЖЕ момент (open_date новой =
close_date старой), для `xc_flipn` — ровно через 1 бар ТФ; пересечения сделок во времени вне переворотов (должно быть 0 — один слот).
Запуск (ВПС3, host python3): python3 analytics/runs/_mx_p12_flipcheck.py backtest_results/m2h/m2h/x12_B_er_flip_2025.zip …
"""
from __future__ import annotations

import json
import sys
import zipfile
from collections import Counter
from datetime import datetime, timedelta

TF = timedelta(hours=2)


def ts(s: str) -> datetime:
    """Время сделки из zip (`2025-01-02 14:00:00+00:00`) — host python без pandas."""
    return datetime.fromisoformat(s)


def trades(path: str) -> list[dict]:
    with zipfile.ZipFile(path) as zf:
        name = next(n for n in zf.namelist() if n.endswith(".json") and not n.endswith("config.json"))
        d = json.loads(zf.read(name))
    return list(d["strategy"].values())[0]["trades"]


def main() -> None:
    for p in sys.argv[1:]:
        t = sorted(trades(p), key=lambda r: r["open_date"])
        rs = Counter(r["exit_reason"] for r in t)
        opens = {(ts(r["open_date"]), bool(r["is_short"])): r for r in t}
        ok = bad = 0
        for r in t:
            if r["exit_reason"] not in ("xc_flip", "xc_flip_p", "xc_flipn"):
                continue
            when = ts(r["close_date"]) + (TF if r["exit_reason"] == "xc_flipn" else timedelta(0))
            nxt = opens.get((when, not bool(r["is_short"])))
            ok += nxt is not None
            bad += nxt is None
        over = 0
        for a, b in zip(t, t[1:]):
            ca, ob = ts(a["close_date"]), ts(b["open_date"])
            if ob < ca or (ob == ca and a["exit_reason"] not in ("xc_flip", "xc_flip_p")):
                over += 1
        tags = Counter(r.get("enter_tag") for r in t)
        print(f"{p.split('/')[-1]}: сделок {len(t)}, Σ {sum(r['profit_abs'] for r in t):+.2f} · выходы {dict(rs)} · входы {dict(tags)} · "
              f"переворотов с обратной сделкой {ok}, без {bad} · пересечений вне переворота {over}")


if __name__ == "__main__":
    main()
