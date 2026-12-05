"""Проверка правки П1 / П2 движка pf2 в режиме live (23.10.2026): даты входа с микросекундами и устаревший датафрейм.

Бэктест эти случаи не воспроизводит (вход ровно на открытии бара, последняя свеча анализа — всегда сигнальная), поэтому
поведение проверяется на реальных данных live-ботов (pair_candles API на 23.10): датафрейм обрезается так, как его видел бот.
ЗАПУСК (VPS-2, образ freqtrade): python3 test_live_p1p2.py <каталог движка> <каталог pair_candles API>
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime, timezone
from types import SimpleNamespace

import pandas as pd

SDIR, API = sys.argv[1], sys.argv[2]
sys.path.insert(0, SDIR)
from MACrossBaseline_2h import MACrossBaseline_2h  # noqa: E402
from MACrossFreqAI_2h import MACrossFreqAI_2h  # noqa: E402


def live_df(bot: str, base: str) -> pd.DataFrame:
    """Датафрейм live-бота с датами в той же единице, что у freqtrade-фидера (datetime64[ms, UTC])."""
    j = json.load(open(os.path.join(API, bot, base + ".json")))
    d = pd.DataFrame(j["data"], columns=j["columns"])
    d["date"] = pd.to_datetime(d["date"], utc=True).astype("datetime64[ms, UTC]")
    return d


class DP:
    """Заглушка dataprovider: отдаёт датафрейм, обрезанный по последней закрытой свече на момент `upto`."""

    def __init__(self, df: pd.DataFrame) -> None:
        self.df, self.upto = df, None

    def get_analyzed_dataframe(self, pair: str, timeframe: str):
        d = self.df if self.upto is None else self.df[self.df["date"] <= pd.Timestamp(self.upto)]
        return d.copy(), datetime.now(timezone.utc)


def make(cls, bot: str):
    cfg = json.load(open(os.path.join(API, "..", bot, "user_data", "config.json")))
    s = cls(cfg)
    s.bot_start()
    return s


def ts(x: str) -> datetime:
    return pd.Timestamp(x, tz="UTC").to_pydatetime()


def run_p1(cls, bot: str, base: str, open_date: str, last_closed: str, sig: str, ent: str) -> None:
    """П1: после закрытия бара входа `_entry_atr` должен вернуть ATR сигнального бара."""
    s = make(cls, bot)
    df = live_df(bot, base)
    s.dp = DP(df)
    s.dp.upto = ts(last_closed)
    pair = f"{base}/USDT:USDT"
    s._use(pair) if hasattr(s, "_use") else None
    tr = SimpleNamespace(open_date_utc=ts(open_date), pair=pair, is_short=False)
    a = s._entry_atr(pair, tr)
    a_sig = float(df.loc[df["date"] == pd.Timestamp(sig, tz="UTC"), "atr"].iloc[0])
    a_ent = float(df.loc[df["date"] == pd.Timestamp(ent, tz="UTC"), "atr"].iloc[0])
    who = "сигнального" if abs(a - a_sig) < 1e-12 else ("бара ВХОДА" if abs(a - a_ent) < 1e-12 else "?")
    print(f"  П1 {bot} {base} вход {open_date}, последняя свеча {last_closed}: ATR {a:.6g} = ATR {who} бара "
          f"(сигнальный {a_sig:.6g}, входа {a_ent:.6g})")


def run_p2(cls, bot: str, base: str, now: str, last_closed: str) -> None:
    """П2: вход разрешён, только если последняя проанализированная свеча — закрывшаяся перед текущим баром."""
    s = make(cls, bot)
    s.dp = DP(live_df(bot, base))
    s.dp.upto = ts(last_closed)
    if not hasattr(s, "_signal_fresh"):
        print(f"  П2 {bot} {base} момент {now}, последняя свеча {last_closed}: проверки нет (движок до правки)")
        return
    ok = s._signal_fresh(f"{base}/USDT:USDT", ts(now))
    print(f"  П2 {bot} {base} момент {now}, последняя свеча {last_closed}: вход {'РАЗРЕШЁН' if ok else 'ЗАПРЕЩЁН'}")


print(f"== движок {SDIR}")
# П1: XMR S bot47 (вход 17.10 12:00:11.698), DASH S bot49 (16.10 18:00:07.733); бар входа уже закрыт (последняя свеча = бар входа)
run_p1(MACrossBaseline_2h, "bot47", "XMR", "2026-10-17 12:00:11.698077", "2026-10-17 12:00", "2026-10-17 10:00", "2026-10-17 12:00")
run_p1(MACrossFreqAI_2h, "bot49", "DASH", "2026-10-16 18:00:07.733189", "2026-10-16 18:00", "2026-10-16 16:00", "2026-10-16 18:00")
# П1, вход посреди бара (слот освободился): DOT S bot47 22.10 16:53:00.907 — сигнальный бар 14:00
run_p1(MACrossBaseline_2h, "bot47", "DOT", "2026-10-22 16:53:00.907683", "2026-10-22 16:00", "2026-10-22 14:00", "2026-10-22 16:00")
# П2: XMR L 18.10 02:00:02 — в момент входа последняя свеча 22:00 (новая 00:00 ещё не проанализирована) → должен быть запрет
run_p2(MACrossBaseline_2h, "bot47", "XMR", "2026-10-18 02:00:02.568718", "2026-10-17 22:00")
run_p2(MACrossFreqAI_2h, "bot48", "XMR", "2026-10-18 02:00:01.368256", "2026-10-17 22:00")
# П2: тот же момент после анализа новой свечи 00:00 → разрешён
run_p2(MACrossBaseline_2h, "bot47", "XMR", "2026-10-18 02:00:12", "2026-10-18 00:00")
# П2: вход посреди бара при освобождении слота (DOT S 16:53, сигнал свечи 14:00) → разрешён, как в бэктесте
run_p2(MACrossBaseline_2h, "bot47", "DOT", "2026-10-22 16:53:00.907683", "2026-10-22 14:00")
run_p2(MACrossFreqAI_2h, "bot48", "SOL", "2026-10-22 16:52:51.887938", "2026-10-22 14:00")
