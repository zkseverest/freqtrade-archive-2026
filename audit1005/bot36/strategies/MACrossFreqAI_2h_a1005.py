"""Сверка live↔bt 05.10.2026 (агент 07): копия-наследник движка ZEC 2h ТОЛЬКО для бэктеста.

Запрещает входы до момента запуска live-бота (`a1005_trade_from` в конфиге): иначе позиции, открытые
бэктестом до старта live, занимают единственный слот и искажают сравнение сделок. Живые боты не меняются.
"""
from __future__ import annotations

import os
import sys
from datetime import datetime, timezone
from typing import Optional

sys.path.insert(0, os.path.dirname(__file__))
from MACrossFreqAI_2h import MACrossFreqAI_2h  # noqa: E402


class MACrossFreqAI_2h_a1005(MACrossFreqAI_2h):
    """Тот же движок + запрет входов до `a1005_trade_from` (UTC)."""

    def confirm_trade_entry(self, pair: str, order_type: str, amount: float, rate: float,
                            time_in_force: str, current_time: datetime,
                            entry_tag: Optional[str], side: str, **kwargs) -> bool:
        """Вход до запуска live-бота запрещён; дальше — логика движка без изменений."""
        tf = (self.config or {}).get("a1005_trade_from")
        if tf and current_time < datetime.fromisoformat(tf).replace(tzinfo=timezone.utc):
            return False
        return super().confirm_trade_entry(pair, order_type, amount, rate, time_in_force,
                                           current_time, entry_tag, side, **kwargs)
