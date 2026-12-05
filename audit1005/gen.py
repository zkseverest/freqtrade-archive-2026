#!/usr/bin/env python3
"""Сверка live↔bt 05.10.2026 (агент 07): сверочные конфиги из живых конфигов ботов.

Живой конфиг без api_server/telegram/db_url; FreqAI — свой identifier, backtest_period_days = live_retrain_hours/24,
начало timerange выровнено на день недели переобучения бота (окна walk-forward кончаются в тот же день, что live-retrain).
"""
from __future__ import annotations
import json
from pathlib import Path

A = Path("/root/freqtrade-ai/audit1005")
END = "20261005"
# бот: (начало timerange, backtest_period_days | None)
PLAN: dict[int, tuple[str, int | None]] = {
    21: ("20260616", 3), 22: ("20260628", 3),                       # PPR 1h, retrain 72 ч (окна кончаются 02.10)
    25: ("20250805", 7), 27: ("20250807", 14), 28: ("20250804", 7),  # MACross 4h ML: вт / чт(14 д) / пн
    29: ("20250806", 7), 30: ("20250807", 7), 31: ("20250807", 7),   # ср / чт / чт
    32: ("20250806", 7),                                            # ср
    36: ("20251106", 7), 37: ("20251106", 7), 38: ("20251106", 7),   # ZEC 2h ML: чт
    39: ("20251106", 7), 40: ("20251106", 7),
    26: ("20260819", None), 33: ("20260908", None), 34: ("20260915", None), 35: ("20260915", None),  # правила
    41: ("20250401", None),                                         # MR-Range: прогрев 18 мес., входы с trade_from
}

for n, (start, bpd) in PLAN.items():
    d = A / f"bot{n}"
    c = json.load(open(d / "config_live.json"))
    for k in ["api_server", "telegram", "db_url", "initial_state"]:
        c.pop(k, None)
    c["timerange"] = f"{start}-{END}"
    if c.get("freqai", {}).get("enabled"):
        c["freqai"]["identifier"] = f"a1005_bot{n}"
        c["freqai"]["backtest_period_days"] = bpd
        c["freqai"]["save_backtest_models"] = False
        assert int(c["freqai"]["live_retrain_hours"]) == bpd * 24, (n, c["freqai"]["live_retrain_hours"], bpd)
    if n == 41:
        c["mr"]["trade_from"] = "2026-10-01 12:00"   # bot41 запущен 01.10 15:25 → первый сигнальный бар 12:00
    c["bot_name"] = f"a1005_bot{n}"
    json.dump(c, open(d / "cfg_bt.json", "w"), ensure_ascii=False, indent=1)
    print(n, c["timerange"], c.get("freqai", {}).get("identifier"), bpd)
