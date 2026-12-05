# Cluster analysis — ppr_short

- k=7, silhouette=0.039
- Silhouette curve: k=2:0.02, k=3:0.02, k=4:0.03, k=5:0.02, k=6:0.03, k=7:0.04

## Overlap анализ

- Средний Jaccard top-20 **внутри кластера**: **0.086**
- Средний Jaccard top-20 **между кластерами**: **0.066**
- Улучшение (within/between): **1.29×**

**Интерпретация:**
- < 1.3× → кластеризация бессмысленна, пары однородны
- 1.3-2.0× → слабая структура, можно но не нужно делать разные модели
- > 2.0× → ОСМЫСЛЕННО делать отдельную модель на кластер

## Состав кластеров

### Cluster 1 (3 пар)

**Пары:** AVAX, DOT, SOL

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 10 шт):
- `macd_extended__hist_energy_20` (3/3 пар)
- `volume__obv_change_50` (2/3 пар)
- `volume__vol_ratio_20` (2/3 пар)
- `sequence_patterns__outside_bar_density_10` (2/3 пар)
- `trend__adx_28` (2/3 пар)
- `time__is_europe` (2/3 пар)
- `multi_timeframe__4h_adx` (2/3 пар)
- `microstructure__cvd_change_20` (2/3 пар)
- `time__dom_cos` (2/3 пар)
- `multi_timeframe__4h_atr_pct` (2/3 пар)

### Cluster 2 (6 пар)

**Пары:** BCH, DASH, OP, SUI, TRX, ZEC

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 3 шт):
- `volume__cmf_50` (5/6 пар)
- `multi_timeframe__1d_trend` (4/6 пар)
- `momentum__stoch_d_14` (3/6 пар)

### Cluster 3 (6 пар)

**Пары:** EGLD, ETH, IOTA, LINK, NEAR, TON

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 6 шт):
- `swing_position__swing_pos_48` (4/6 пар)
- `volatility__gk_vol_30` (4/6 пар)
- `multi_timeframe__1d_trend` (3/6 пар)
- `swing_position__dist_to_high_8` (3/6 пар)
- `volatility__atr_7` (3/6 пар)
- `multi_timeframe__1d_vs_1h_atr_ratio` (3/6 пар)

### Cluster 4 (4 пар)

**Пары:** 1000SHIB, ARPA, QTUM, XMR

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 15 шт):
- `volatility__bb_width_20` (3/4 пар)
- `microstructure__close_position` (3/4 пар)
- `returns__cum_ret_5` (3/4 пар)
- `multi_timeframe__1d_trend` (2/4 пар)
- `volatility__atr_7` (2/4 пар)
- `time__hour_sin` (2/4 пар)
- `macd_extended__price_macd_corr_20` (2/4 пар)
- `multi_timeframe__1d_ema_dist_20` (2/4 пар)
- `microstructure__cvd_change_20` (2/4 пар)
- `trend__dmn_28` (2/4 пар)
- `macd_extended__divergence_10` (2/4 пар)
- `time__dow_cos` (2/4 пар)
- `microstructure__true_range_rel` (2/4 пар)
- `volume__obv` (2/4 пар)
- `swing_position__dist_to_high_24` (2/4 пар)

### Cluster 5 (6 пар)

**Пары:** BTC, DOGE, FIL, POL, TAO, XLM

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 8 шт):
- `time__dom_sin` (5/6 пар)
- `multi_timeframe__1d_trend` (4/6 пар)
- `volume__cmf_20` (4/6 пар)
- `swing_position__dist_to_high_16` (3/6 пар)
- `volume__mfi_14` (3/6 пар)
- `volatility__bb_width_50` (3/6 пар)
- `time__hours_to_friday_8utc` (3/6 пар)
- `returns__autocorr_1_20` (3/6 пар)

### Cluster 6 (5 пар)

**Пары:** ADA, ATOM, BNB, ENJ, HBAR

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 3 шт):
- `swing_position__dist_to_high_8` (3/5 пар)
- `volatility__realized_vol_10` (3/5 пар)
- `multi_timeframe__1d_ema_dist_20` (3/5 пар)

### Cluster 7 (6 пар)

**Пары:** 1INCH, AAVE, BAND, LTC, SUSHI, XRP

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 7 шт):
- `multi_timeframe__4h_adx` (4/6 пар)
- `volatility__atr_ratio_200` (4/6 пар)
- `regime__vol_regime` (3/6 пар)
- `macd_extended__bars_since_hist_flip` (3/6 пар)
- `macd_extended__macd_zscore_50` (3/6 пар)
- `regime__ret_skew_50` (3/6 пар)
- `regime__hurst_50` (3/6 пар)
