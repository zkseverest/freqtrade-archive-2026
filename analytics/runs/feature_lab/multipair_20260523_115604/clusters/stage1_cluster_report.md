# Cluster analysis — stage1

- k=7, silhouette=0.102
- Silhouette curve: k=2:0.08, k=3:0.07, k=4:0.08, k=5:0.08, k=6:0.08, k=7:0.10

## Overlap анализ

- Средний Jaccard top-20 **внутри кластера**: **0.227**
- Средний Jaccard top-20 **между кластерами**: **0.206**
- Улучшение (within/between): **1.10×**

**Интерпретация:**
- < 1.3× → кластеризация бессмысленна, пары однородны
- 1.3-2.0× → слабая структура, можно но не нужно делать разные модели
- > 2.0× → ОСМЫСЛЕННО делать отдельную модель на кластер

## Состав кластеров

### Cluster 1 (7 пар)

**Пары:** ADA, ATOM, DASH, DOGE, EGLD, FIL, XRP

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 11 шт):
- `momentum_agg_max` (7/7 пар)
- `time_agg_min` (6/7 пар)
- `swing_position_agg_mean` (5/7 пар)
- `multi_timeframe_pca_pc2` (5/7 пар)
- `volume_agg_max` (5/7 пар)
- `volume_pca_pc2` (5/7 пар)
- `trend_agg_range` (4/7 пар)
- `multi_timeframe_pca_pc1` (4/7 пар)
- `swing_position_agg_range` (4/7 пар)
- `multi_timeframe_agg_range` (4/7 пар)
- `multi_timeframe_agg_min` (4/7 пар)

### Cluster 2 (7 пар)

**Пары:** 1000SHIB, BAND, BNB, ENJ, HBAR, NEAR, SUI

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 8 шт):
- `multi_timeframe_pca_pc2` (7/7 пар)
- `time_agg_min` (5/7 пар)
- `trend_agg_min` (5/7 пар)
- `ichimoku_agg_range` (5/7 пар)
- `momentum_agg_max` (5/7 пар)
- `volume_agg_max` (4/7 пар)
- `regime_agg_mean` (4/7 пар)
- `volatility_agg_std` (4/7 пар)

### Cluster 3 (7 пар)

**Пары:** AVAX, ETH, LTC, POL, SOL, SUSHI, XMR

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 14 шт):
- `volume_agg_min` (7/7 пар)
- `volatility_agg_range` (6/7 пар)
- `regime_agg_min` (5/7 пар)
- `time_agg_range` (5/7 пар)
- `momentum_agg_max` (5/7 пар)
- `multi_timeframe_pca_pc1` (5/7 пар)
- `time_agg_min` (5/7 пар)
- `multi_timeframe_agg_min` (5/7 пар)
- `volatility_agg_std` (5/7 пар)
- `sequence_patterns_pca_pc2` (4/7 пар)
- `regime_agg_mean` (4/7 пар)
- `returns_pca_pc2` (4/7 пар)
- `multi_timeframe_agg_max` (4/7 пар)
- `multi_timeframe_agg_range` (4/7 пар)

### Cluster 4 (7 пар)

**Пары:** 1INCH, AAVE, BTC, DOT, QTUM, TON, XLM

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 11 шт):
- `regime_agg_min` (6/7 пар)
- `ichimoku_agg_range` (5/7 пар)
- `swing_position_agg_range` (5/7 пар)
- `trend_pca_pc2` (5/7 пар)
- `returns_pca_pc1` (4/7 пар)
- `returns_agg_std` (4/7 пар)
- `macd_extended_agg_range` (4/7 пар)
- `ichimoku_pca_pc1` (4/7 пар)
- `volume_pca_pc2` (4/7 пар)
- `multi_timeframe_agg_std` (4/7 пар)
- `multi_timeframe_agg_mean` (4/7 пар)

### Cluster 5 (3 пар)

**Пары:** ARPA, OP, ZEC

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 14 шт):
- `multi_timeframe_agg_min` (3/3 пар)
- `ichimoku_agg_range` (3/3 пар)
- `regime_agg_mean` (3/3 пар)
- `multi_timeframe_pca_pc1` (2/3 пар)
- `time_agg_min` (2/3 пар)
- `sequence_patterns_agg_mean` (2/3 пар)
- `regime_pca_pc2` (2/3 пар)
- `swing_position_agg_min` (2/3 пар)
- `microstructure_pca_pc2` (2/3 пар)
- `multi_timeframe_agg_std` (2/3 пар)
- `volatility_agg_std` (2/3 пар)
- `macd_extended_agg_range` (2/3 пар)
- `time_pca_pc1` (2/3 пар)
- `regime_agg_max` (2/3 пар)

### Cluster 6 (3 пар)

**Пары:** BCH, IOTA, TRX

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 16 шт):
- `microstructure_pca_pc2` (3/3 пар)
- `volume_agg_max` (3/3 пар)
- `multi_timeframe_pca_pc1` (2/3 пар)
- `returns_pca_pc2` (2/3 пар)
- `sequence_patterns_agg_std` (2/3 пар)
- `multi_timeframe_agg_min` (2/3 пар)
- `microstructure_agg_min` (2/3 пар)
- `sequence_patterns_agg_range` (2/3 пар)
- `ichimoku_pca_pc2` (2/3 пар)
- `microstructure_agg_mean` (2/3 пар)
- `volatility_agg_range` (2/3 пар)
- `time_agg_range` (2/3 пар)
- `time_agg_min` (2/3 пар)
- `regime_pca_pc1` (2/3 пар)
- `multi_timeframe_agg_range` (2/3 пар)

### Cluster 7 (2 пар)

**Пары:** LINK, TAO

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 32 шт):
- `time_agg_min` (2/2 пар)
- `microstructure_agg_max` (2/2 пар)
- `microstructure_agg_min` (2/2 пар)
- `macd_extended_agg_min` (2/2 пар)
- `microstructure_pca_pc2` (2/2 пар)
- `volume_pca_pc2` (2/2 пар)
- `swing_position_agg_std` (2/2 пар)
- `momentum_agg_range` (2/2 пар)
- `trend_pca_pc1` (1/2 пар)
- `trend_agg_min` (1/2 пар)
- `returns_pca_pc2` (1/2 пар)
- `sequence_patterns_agg_range` (1/2 пар)
- `sequence_patterns_agg_min` (1/2 пар)
- `regime_pca_pc2` (1/2 пар)
- `swing_position_agg_min` (1/2 пар)
