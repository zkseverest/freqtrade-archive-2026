# Cluster analysis — stage1

- k=7, silhouette=0.109
- Silhouette curve: k=2:0.08, k=3:0.09, k=4:0.10, k=5:0.10, k=6:0.10, k=7:0.11

## Overlap анализ

- Средний Jaccard top-20 **внутри кластера**: **0.172**
- Средний Jaccard top-20 **между кластерами**: **0.168**
- Улучшение (within/between): **1.02×**

**Интерпретация:**
- < 1.3× → кластеризация бессмысленна, пары однородны
- 1.3-2.0× → слабая структура, можно но не нужно делать разные модели
- > 2.0× → ОСМЫСЛЕННО делать отдельную модель на кластер

## Состав кластеров

### Cluster 1 (5 пар)

**Пары:** ADA, BTC, FIL, IOTA, TON

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 9 шт):
- `regime__ret_skew_50` (4/5 пар)
- `multi_timeframe__4h_adx` (4/5 пар)
- `trend__ema_spread_50_200` (4/5 пар)
- `volume__obv_change_50` (4/5 пар)
- `regime__vol_regime` (4/5 пар)
- `trend__adx_14` (4/5 пар)
- `multi_timeframe__1d_ema_dist_20` (3/5 пар)
- `regime__ret_kurt_50` (3/5 пар)
- `volume__obv` (3/5 пар)

### Cluster 2 (8 пар)

**Пары:** 1000SHIB, AAVE, ATOM, DASH, DOT, EGLD, QTUM, SUI

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 10 шт):
- `multi_timeframe__4h_atr_pct` (8/8 пар)
- `volume__obv` (6/8 пар)
- `regime__vol_regime` (5/8 пар)
- `multi_timeframe__4h_ema_dist_20` (5/8 пар)
- `multi_timeframe__1d_trend` (5/8 пар)
- `volume__obv_change_50` (4/8 пар)
- `regime__ret_skew_50` (4/8 пар)
- `multi_timeframe__1d_ema_dist_20` (4/8 пар)
- `returns__autocorr_1_50` (4/8 пар)
- `regime__trend_strength_100` (4/8 пар)

### Cluster 3 (3 пар)

**Пары:** 1INCH, BCH, ENJ

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 14 шт):
- `microstructure__cvd_change_50` (3/3 пар)
- `regime__trend_strength_100` (3/3 пар)
- `regime__ret_kurt_50` (3/3 пар)
- `multi_timeframe__1d_trend` (2/3 пар)
- `volatility__bb_width_50` (2/3 пар)
- `regime__ret_skew_50` (2/3 пар)
- `volatility__realized_vol_10` (2/3 пар)
- `multi_timeframe__1d_ema_dist_20` (2/3 пар)
- `volume__obv_change_50` (2/3 пар)
- `multi_timeframe__4h_adx` (2/3 пар)
- `regime__trend_strength_50` (2/3 пар)
- `volume__obv` (2/3 пар)
- `trend__ema_spread_50_200` (2/3 пар)
- `returns__autocorr_1_50` (2/3 пар)

### Cluster 4 (2 пар)

**Пары:** DOGE, LINK

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 34 шт):
- `volume__obv_change_50` (2/2 пар)
- `time__dow_sin` (2/2 пар)
- `multi_timeframe__4h_rsi_14` (2/2 пар)
- `time__dom_sin` (2/2 пар)
- `multi_timeframe__1d_ema_dist_20` (2/2 пар)
- `momentum__cci_21` (2/2 пар)
- `multi_timeframe__4h_price_vs_ema200` (1/2 пар)
- `volatility__bb_width_50` (1/2 пар)
- `regime__ret_kurt_50` (1/2 пар)
- `macd_extended__macd_zscore_50` (1/2 пар)
- `multi_timeframe__1d_atr_pct` (1/2 пар)
- `momentum__cci_28` (1/2 пар)
- `volume__cmf_50` (1/2 пар)
- `time__hours_to_friday_8utc` (1/2 пар)
- `multi_timeframe__4h_ema_dist_20` (1/2 пар)

### Cluster 5 (9 пар)

**Пары:** AVAX, ETH, LTC, OP, POL, SOL, TAO, TRX, XMR

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 10 шт):
- `volume__obv` (9/9 пар)
- `volatility__realized_vol_10` (6/9 пар)
- `volatility__realized_vol_60` (5/9 пар)
- `multi_timeframe__1d_atr_pct` (5/9 пар)
- `multi_timeframe__1d_ema_dist_20` (5/9 пар)
- `returns__autocorr_1_50` (5/9 пар)
- `multi_timeframe__1d_trend` (5/9 пар)
- `regime__ret_kurt_50` (5/9 пар)
- `regime__ret_skew_50` (5/9 пар)
- `regime__trend_strength_100` (5/9 пар)

### Cluster 6 (3 пар)

**Пары:** BNB, XRP, ZEC

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 12 шт):
- `volume__obv_change_50` (3/3 пар)
- `regime__vol_regime` (3/3 пар)
- `multi_timeframe__1d_trend` (3/3 пар)
- `time__dom_sin` (3/3 пар)
- `multi_timeframe__4h_ema_dist_20` (3/3 пар)
- `microstructure__cvd_change_50` (2/3 пар)
- `time__dom_cos` (2/3 пар)
- `multi_timeframe__4h_adx` (2/3 пар)
- `multi_timeframe__1d_ema_dist_20` (2/3 пар)
- `volatility__bb_width_50` (2/3 пар)
- `multi_timeframe__1d_vs_1h_atr_ratio` (2/3 пар)
- `volume__mfi_14` (2/3 пар)

### Cluster 7 (6 пар)

**Пары:** ARPA, BAND, HBAR, NEAR, SUSHI, XLM

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 14 шт):
- `time__dom_cos` (6/6 пар)
- `regime__vol_regime` (4/6 пар)
- `multi_timeframe__4h_price_vs_ema200` (4/6 пар)
- `multi_timeframe__1d_trend` (4/6 пар)
- `time__dom_sin` (4/6 пар)
- `volume__obv` (4/6 пар)
- `multi_timeframe__4h_atr_pct` (4/6 пар)
- `multi_timeframe__1d_ema_dist_20` (4/6 пар)
- `volatility__realized_vol_60` (3/6 пар)
- `multi_timeframe__4h_ema_dist_20` (3/6 пар)
- `regime__ret_kurt_50` (3/6 пар)
- `regime__ret_skew_50` (3/6 пар)
- `multi_timeframe__4h_adx` (3/6 пар)
- `macd_extended__signal_zscore_50` (3/6 пар)
