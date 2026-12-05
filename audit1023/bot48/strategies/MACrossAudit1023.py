"""Сверка live↔bt 23.10.2026 (агент 07): наследники движка pf2 ТОЛЬКО для бэктеста bot47–49.

Живые боты не меняются. Секция конфига `audit1023`:
- `live_start` — запуск live (UTC): входы раньше запрещены;
- `switch` / `old_limit` / `new_pairs` — рестарт 21.10 с новым конфигом: до него лимит позиций прежний и ноги OP нет;
- `pred_dir` (только ML) — предсказания live: `<бот>.pkl` (historic_predictions бота) + `<бот>/<БАЗА>.json` (pair_candles API);
  FreqAI в бэктесте не обучается, гейт видит те же `&-*` / `do_predict`, что видел live;
- `live_bars` (только ML) — длина live-датафрейма (≈ 2500 свечей): порог гейта считается по событиям в этом окне, как в live.
"""
from __future__ import annotations

import json
import os
import sys
from datetime import datetime
from typing import Optional

import numpy as np
import pandas as pd
from freqtrade.persistence import Trade

sys.path.insert(0, os.path.dirname(__file__))
from MACrossBaseline_2h import MACrossBaseline_2h  # noqa: E402
from MACrossFreqAI_2h import MACrossFreqAI_2h  # noqa: E402


def _audit_ok(cfg: dict, pair: str, current_time: datetime) -> bool:
    """Вход разрешён: после запуска live; до рестарта 21.10 — без новых пар и в пределах прежнего лимита позиций."""
    a = cfg.get("audit1023", {}) or {}
    if current_time < pd.Timestamp(a["live_start"]):
        return False
    if current_time < pd.Timestamp(a["switch"]):
        if pair in (a.get("new_pairs") or []):
            return False
        if Trade.get_open_trade_count() >= int(a["old_limit"]):
            return False
    return True


class MACrossBaseline_2h_a1023(MACrossBaseline_2h):
    """bot47: тот же движок + ограничения окна live."""

    def confirm_trade_entry(self, pair: str, order_type: str, amount: float, rate: float,
                            time_in_force: str, current_time: datetime,
                            entry_tag: Optional[str], side: str, **kwargs) -> bool:
        """Ограничения окна live, дальше — логика движка без изменений."""
        if not _audit_ok(self.config, pair, current_time):
            return False
        return super().confirm_trade_entry(pair, order_type, amount, rate, time_in_force,
                                           current_time, entry_tag, side, **kwargs)


class _LivePreds:
    """Замена FreqAI: подклеивает к датафрейму предсказания, которые выдал live-бот (по дате свечи)."""

    def __init__(self, pred_dir: str, bot: str) -> None:
        self.pred_dir, self.bot = pred_dir, bot
        self.hist = pd.read_pickle(os.path.join(pred_dir, f"{bot}.pkl"))

    def _preds(self, pair: str) -> pd.DataFrame:
        """Предсказания пары: pkl (история до 21.10) + pair_candles API (до 23.10); при пересечении — API."""
        parts = []
        h = self.hist.get(pair)
        if h is not None:
            h = h.rename(columns={"date_pred": "date"})
            parts.append(h)
        fn = os.path.join(self.pred_dir, self.bot, pair.split("/")[0] + ".json")
        if os.path.exists(fn):
            j = json.load(open(fn))
            parts.append(pd.DataFrame(j["data"], columns=j["columns"]))
        out = []
        for p in parts:
            p = p.copy()
            p["date"] = pd.to_datetime(p["date"], utc=True)
            cols = ["date", "do_predict"] + [c for c in p.columns
                                            if c.startswith("&-") and not c.endswith(("_mean", "_std"))]
            out.append(p[cols])
        d = pd.concat(out, ignore_index=True)
        return d.drop_duplicates("date", keep="last").sort_values("date")

    def start(self, dataframe: pd.DataFrame, metadata: dict, strategy) -> pd.DataFrame:
        p = self._preds(metadata["pair"])
        p["date"] = p["date"].astype(dataframe["date"].dtype)
        df = dataframe.merge(p, on="date", how="left")
        df["do_predict"] = df["do_predict"].fillna(0.0)
        for c in p.columns:
            if c.startswith("&-"):
                df[c] = df[c].fillna(0.0)
        return df

    def shutdown(self, *args, **kwargs) -> None:
        pass


class MACrossFreqAI_2h_a1023(MACrossFreqAI_2h):
    """bot48 / bot49: тот же движок, предсказания — из live, порог гейта — по окну live."""

    def bot_start(self, **kwargs) -> None:
        super().bot_start(**kwargs)
        a = self.config.get("audit1023", {}) or {}
        self.freqai = _LivePreds(a["pred_dir"], a["bot"])
        self._live_bars = int(a.get("live_bars", 0))

    def _event_quantile(self, dataframe: pd.DataFrame, col: str, q: float) -> pd.Series:
        """Как в движке, но окно событий ограничено последними `live_bars` свечами (длина live-датафрейма)."""
        if getattr(self, "_live_bars", 0) <= 0:
            return super()._event_quantile(dataframe, col, q)
        is_ev = dataframe["cross_dir"] != 0
        if self.thr_mask_do_predict and "do_predict" in dataframe.columns:
            is_ev &= dataframe["do_predict"].astype(bool)
        pos = np.flatnonzero(is_ev.to_numpy())
        vals = dataframe[col].to_numpy(dtype=float)[pos]
        out = np.full(len(pos), np.nan)
        for k in range(len(pos)):
            j0 = int(np.searchsorted(pos, pos[k] - (self._live_bars - 1), side="left"))
            prev = vals[max(j0, k - self.pred_window):k]
            if len(prev) >= self.pred_min_events:
                out[k] = np.quantile(prev, q)
        thr = pd.Series(np.nan, index=dataframe.index)
        thr.iloc[pos] = out
        return thr.ffill()

    def confirm_trade_entry(self, pair: str, order_type: str, amount: float, rate: float,
                            time_in_force: str, current_time: datetime,
                            entry_tag: Optional[str], side: str, **kwargs) -> bool:
        """Ограничения окна live, дальше — логика движка без изменений."""
        if not _audit_ok(self.config, pair, current_time):
            return False
        return super().confirm_trade_entry(pair, order_type, amount, rate, time_in_force,
                                           current_time, entry_tag, side, **kwargs)
