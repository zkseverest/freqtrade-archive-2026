# Cluster analysis — ppr_long

- k=7, silhouette=0.032
- Silhouette curve: k=2:0.02, k=3:0.02, k=4:0.03, k=5:0.03, k=6:0.03, k=7:0.03

## Overlap анализ

- Средний Jaccard top-20 **внутри кластера**: **0.084**
- Средний Jaccard top-20 **между кластерами**: **0.064**
- Улучшение (within/between): **1.31×**

**Интерпретация:**
- < 1.3× → кластеризация бессмысленна, пары однородны
- 1.3-2.0× → слабая структура, можно но не нужно делать разные модели
- > 2.0× → ОСМЫСЛЕННО делать отдельную модель на кластер

## Состав кластеров

### Cluster 1 (2 пар)

**Пары:** LINK, XLM

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 38 шт):
- `regime__vol_regime` (2/2 пар)
- `ichimoku__tk_spread` (2/2 пар)
- `volume__vol_ratio_20` (1/2 пар)
- `regime__ret_kurt_50` (1/2 пар)
- `trend__macd` (1/2 пар)
- `macd_extended__macd_zscore_50` (1/2 пар)
- `swing_position__dist_to_low_16` (1/2 пар)
- `swing_position__dist_to_high_16` (1/2 пар)
- `sequence_patterns__inside_bar_density_20` (1/2 пар)
- `time__dow_cos` (1/2 пар)
- `time__month_cos` (1/2 пар)
- `swing_position__dist_to_high_240` (1/2 пар)
- `microstructure__true_range_rel` (1/2 пар)
- `sequence_patterns__is_wr4` (1/2 пар)
- `time__is_weekend` (1/2 пар)

### Cluster 2 (6 пар)

**Пары:** BCH, DOGE, ENJ, FIL, OP, SUSHI

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 5 шт):
- `ichimoku__cloud_thickness` (5/6 пар)
- `multi_timeframe__1d_trend` (4/6 пар)
- `regime__hurst_50` (4/6 пар)
- `momentum__cci_21` (4/6 пар)
- `sequence_patterns__inside_bar_density_20` (3/6 пар)

### Cluster 3 (7 пар)

**Пары:** 1INCH, ATOM, AVAX, BAND, EGLD, SUI, ZEC

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 2 шт):
- `macd_extended__bars_since_macd_zero_cross` (5/7 пар)
- `returns__autocorr_1_50` (4/7 пар)

### Cluster 4 (5 пар)

**Пары:** HBAR, IOTA, NEAR, QTUM, TON

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 8 шт):
- `macd_extended__bars_since_hist_flip` (4/5 пар)
- `regime__choppiness_14` (4/5 пар)
- `volume__obv_change_10` (3/5 пар)
- `volume__obv` (3/5 пар)
- `swing_position__dist_to_high_24` (3/5 пар)
- `momentum__cci_21` (3/5 пар)
- `regime__ret_skew_50` (3/5 пар)
- `sequence_patterns__range_expansion_5_20` (3/5 пар)

### Cluster 5 (5 пар)

**Пары:** 1000SHIB, ADA, BTC, TAO, XRP

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 4 шт):
- `trend__dmn_28` (3/5 пар)
- `volume__cmf_20` (3/5 пар)
- `multi_timeframe__1d_atr_pct` (3/5 пар)
- `volatility__realized_vol_30` (3/5 пар)

### Cluster 6 (5 пар)

**Пары:** AAVE, DASH, SOL, TRX, XMR

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 6 шт):
- `volatility__atr_ratio_200` (5/5 пар)
- `multi_timeframe__1d_vs_1h_atr_ratio` (4/5 пар)
- `volume__obv` (4/5 пар)
- `trend__adx_28` (3/5 пар)
- `sequence_patterns__close_pos_in_3_range` (3/5 пар)
- `macd_extended__price_macd_corr_20` (3/5 пар)

### Cluster 7 (6 пар)

**Пары:** ARPA, BNB, DOT, ETH, LTC, POL

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 4 шт):
- `returns__autocorr_1_50` (4/6 пар)
- `sequence_patterns__inside_bar_density_10` (3/6 пар)
- `time__dom_cos` (3/6 пар)
- `macd_extended__hist_acceleration` (3/6 пар)
