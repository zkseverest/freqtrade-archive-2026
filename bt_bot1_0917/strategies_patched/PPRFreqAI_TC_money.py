"""
PPRFreqAI_TC_money — база для money-стратегий TC (traj_slope) с ФИКСИРОВАННЫМ набором фич.
====================================================================================

Назначение: денежный тест отобранных наборов (свип порога входа на обученной модели).
В отличие от исследовательской v23_dtfl (feature_mode + конфиг-driven feature_keep),
здесь набор фич ЗАШИТ в подклассе (`_KEEP`) — это даёт ДЕТЕРМИНИРОВАННУЮ схему фич:
FreqAI при reuse проверяет фичи на dataframe.tail(1); итерация по `_KEEP` (а не по
выхлопу FL-модуля) гарантирует один и тот же набор колонок на любой длине df.

Фичи считаются в feature_engineering_EXPAND_BASIC (не standard) — по правилу агента 03.
Каждая фича из `_KEEP` (формат "{group}__{col}") берётся из FL-модуля fl_<group>.build();
если модуль на коротком df не отдал колонку (pandas_ta → None при нехватке истории) —
эмитим 0.0 (значения при reuse не используются, нужна только стабильная схема).

Вход/выход/таргет (traj_slope T1 + опц. regime_persistence T2-гейт) наследуются от DT.
Подкласс задаёт ТОЛЬКО `_KEEP`. dt_second_target/primary_target — из конфига.
"""
from __future__ import annotations

import logging
import time
from typing import Any, Dict, List

import numpy as np
import pandas as pd
from pandas import DataFrame

from PPRFreqAI_1h_ATR_DT import PPRFreqAI_1h_ATR_DT

# FL-модули (точные, скопированы в strategies/). Каждый: GROUP + build(df)->DataFrame.
import fl_impulse, fl_strategy_metrics, fl_swing_position, fl_trend, fl_volume
import fl_time_features, fl_multi_timeframe, fl_ichimoku, fl_levels
import fl_macd_extended, fl_momentum, fl_prediction_proxy, fl_smart_money
import fl_f0  # точная копия инкумбент-набора F0 с обработкой (норм/clip/fillna) — Ошибка #30

_FL_MODULES = [
    fl_impulse, fl_strategy_metrics, fl_swing_position, fl_trend, fl_volume,
    fl_time_features, fl_multi_timeframe, fl_ichimoku, fl_levels,
    fl_macd_extended, fl_momentum, fl_prediction_proxy, fl_smart_money, fl_f0,
]
_REGISTRY: Dict[str, Any] = {m.GROUP: m.build for m in _FL_MODULES}
_SRC_COLS = ("date", "open", "high", "low", "close", "volume")
logger = logging.getLogger(__name__)
# Порог отставания файла кросс-рыночной пары от последней свечи, после которого пишем предупреждение
# (аудит bot1 2026-09-17: BTC/SOL-файлы не обновлялись с 23.06, признаки были константой весь форвард).
_CORR_STALE_WARN_H = 3.0


class PPRFreqAI_TC_money(PPRFreqAI_1h_ATR_DT):
    """База money-стратегий: фичсет ЗАШИТ в `_KEEP` подкласса, эмит в expand_basic."""

    # Переопределяется в подклассе: список "{group}__{col}".
    _KEEP: List[str] = []

    def __init__(self, config: Dict[str, Any] = None) -> None:
        super().__init__(config)
        if not self._KEEP:
            raise ValueError(f"{type(self).__name__}._KEEP пуст — задайте набор фич в подклассе")
        unknown = {k.split("__", 1)[0] for k in self._KEEP} - set(_REGISTRY)
        if unknown:
            raise ValueError(f"_KEEP: неизвестные FL-группы {unknown}; доступно: {sorted(_REGISTRY)}")
        # Группы, которые реально нужны (по составу _KEEP).
        self._groups: List[str] = sorted({k.split("__", 1)[0] for k in self._KEEP})

    # ── фичи: фикс-набор _KEEP, эмит в expand_basic (стабильная схема для reuse) ──
    def feature_engineering_expand_basic(
        self, dataframe: DataFrame, metadata: dict, **kwargs
    ) -> DataFrame:
        if dataframe.empty:
            return dataframe
        src = dataframe[[c for c in _SRC_COLS if c in dataframe.columns]].copy()
        if "date" in src.columns:
            src.index = pd.DatetimeIndex(src["date"])
        # Считаем нужные FL-группы один раз; короткий df → None (заполним 0.0 ниже).
        by_group: Dict[str, Any] = {}
        for g in self._groups:
            try:
                by_group[g] = _REGISTRY[g](src.copy())
            except Exception:
                by_group[g] = None
        # Итерация по _KEEP (а НЕ по выхлопу модуля) → детерминированная схема.
        for name in self._KEEP:
            g, col = name.split("__", 1)
            feats = by_group.get(g)
            if feats is not None and col in feats.columns:
                s = feats[col].replace([np.inf, -np.inf], np.nan).fillna(0.0)
                dataframe[f"%-{name}"] = s.astype("float32").values
            else:
                dataframe[f"%-{name}"] = np.float32(0.0)
        # Cross-market (если _CORR_PAIRS задан в подклассе): прямое чтение feather BTC/ETH/SOL,
        # эмит 6 фич atr_pct_14/ema50_slope per-пара. БЕЗ FreqAI corr-механизма (include_corr_
        # pairlist=[]) — тот дублирует ВСЕ expand_basic фичи ×N_corr. Прямое чтение даёт ровно 6.
        if getattr(self, "_CORR_PAIRS", None):
            self._add_cross_market(dataframe)
        return dataframe

    @staticmethod
    def _read_feather_retry(path: str, tries: int = 3, pause_s: float = 1.0) -> pd.DataFrame:
        """Чтение feather с повтором: в dry-run файл может в этот момент переписываться фоновой
        докачкой данных (cron, аудит 2026-09-17). После исчерпания попыток — исключение."""
        for attempt in range(tries):
            try:
                return pd.read_feather(path)
            except Exception:
                if attempt == tries - 1:
                    raise
                time.sleep(pause_s)
        return pd.DataFrame()

    def informative_pairs(self) -> list:
        """База (4h whitelist) + cross-market пары на ТФ стратегии: в dry-run/live провайдер
        данных держит их свечи свежими (аудит 2026-09-17), в бэктесте читаются из datadir."""
        pairs = list(super().informative_pairs())
        for p in getattr(self, "_CORR_PAIRS", None) or []:
            if (p, self.timeframe) not in pairs:
                pairs.append((p, self.timeframe))
        return pairs

    def _merge_live_candles(self, cdf: pd.DataFrame, pair: str) -> pd.DataFrame:
        """Только dry-run/live: дополнить файл свечами провайдера данных (последняя закрытая свеча
        есть сразу, без отставания cron-докачки). Бэктест не трогаем — паритет с исследованием."""
        from freqtrade.enums import RunMode
        if self.dp is None or self.dp.runmode not in (RunMode.DRY_RUN, RunMode.LIVE):
            return cdf
        try:
            ldf = self.dp.get_pair_dataframe(pair=pair, timeframe=self.timeframe)
        except Exception as exc:
            logger.warning("cross-market %s: свечи провайдера недоступны (%s)", pair, exc)
            return cdf
        if ldf is None or ldf.empty:
            return cdf
        cols = [c for c in _SRC_COLS if c in ldf.columns and c in cdf.columns]
        ldf = ldf[cols].copy()
        ldf["date"] = pd.to_datetime(ldf["date"], utc=True)
        out = pd.concat([cdf[cols], ldf], ignore_index=True)
        out["date"] = pd.to_datetime(out["date"], utc=True)
        return out.drop_duplicates("date", keep="last").sort_values("date").reset_index(drop=True)

    def _add_cross_market(self, dataframe: DataFrame) -> None:
        """Эмит 6 cross-market фич (atr_pct_14, ema50_slope для каждой из _CORR_PAIRS) —
        прямое чтение <PAIR>-1h-futures.feather, выравнивание по датам main-пары (ffill).

        ⚠️ В dry-run/live FreqAI НЕ обновляет эти файлы (пары нет в whitelist/corr_pairlist) —
        свежесть обеспечивает внешняя докачка (cron). При отставании файла пишем предупреждение."""
        import os
        import talib.abstract as _ta
        eps = 1e-9
        datadir = self.config.get("datadir")
        if not datadir:
            ud = str(self.config.get("user_data_dir", "/freqtrade/user_data"))
            exch = self.config.get("exchange", {}).get("name", "binance").lower()
            datadir = os.path.join(ud, "data", exch)
        main_dates = pd.DatetimeIndex(pd.to_datetime(dataframe["date"], utc=True))
        for pair in self._CORR_PAIRS:
            tag = pair.split("/")[0].lower()  # BTC/USDT:USDT -> btc
            ptag = pair.replace("/", "_").replace(":", "_")
            fpath = os.path.join(datadir, "futures", f"{ptag}-1h-futures.feather")
            atr_col, ema_col = f"%-cm_atr_{tag}", f"%-cm_ema_{tag}"
            if not os.path.exists(fpath):
                dataframe[atr_col] = np.float32(0.0)
                dataframe[ema_col] = np.float32(0.0)
                continue
            cdf = self._read_feather_retry(fpath)
            cdf["date"] = pd.to_datetime(cdf["date"], utc=True)
            cdf = self._merge_live_candles(cdf, pair)
            lag_h = (main_dates.max() - cdf["date"].max()).total_seconds() / 3600.0
            if lag_h > _CORR_STALE_WARN_H:
                logger.warning(
                    "cross-market %s: файл отстаёт на %.1f ч (последняя свеча %s) — признаки "
                    "%s/%s заморожены ffill", pair, lag_h, cdf["date"].max(), atr_col, ema_col,
                )
            c = cdf["close"]
            atr_pct = (_ta.ATR(cdf, timeperiod=14) / (c + eps)).clip(0.0, 0.1)
            ema50 = _ta.EMA(cdf, timeperiod=50)
            ema_slope = ((ema50 - ema50.shift(20)) / (ema50 + eps)).clip(-0.05, 0.05)
            idx = cdf["date"]
            atr_s = pd.Series(atr_pct.values, index=idx).reindex(main_dates).ffill().fillna(0.0)
            ema_s = pd.Series(ema_slope.values, index=idx).reindex(main_dates).ffill().fillna(0.0)
            dataframe[atr_col] = atr_s.astype("float32").values
            dataframe[ema_col] = ema_s.astype("float32").values

    # ── standard: фичи уже эмитированы в expand_basic; ничего не добавляем ──
    def feature_engineering_standard(
        self, dataframe: DataFrame, metadata: dict, **kwargs
    ) -> DataFrame:
        return dataframe
