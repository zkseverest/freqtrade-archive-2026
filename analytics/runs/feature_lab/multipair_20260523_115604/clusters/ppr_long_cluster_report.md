# Cluster analysis — ppr_long

- k=7, silhouette=0.054
- Silhouette curve: k=2:0.05, k=3:0.04, k=4:0.04, k=5:0.05, k=6:0.05, k=7:0.05

## Overlap анализ

- Средний Jaccard top-20 **внутри кластера**: **0.204**
- Средний Jaccard top-20 **между кластерами**: **0.173**
- Улучшение (within/between): **1.18×**

**Интерпретация:**
- < 1.3× → кластеризация бессмысленна, пары однородны
- 1.3-2.0× → слабая структура, можно но не нужно делать разные модели
- > 2.0× → ОСМЫСЛЕННО делать отдельную модель на кластер

## Состав кластеров

### Cluster 1 (3 пар)

**Пары:** DOGE, ETH, SUI

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 21 шт):
- `sequence_patterns_pca_pc1` (3/3 пар)
- `multi_timeframe_pca_pc2` (3/3 пар)
- `microstructure_agg_range` (2/3 пар)
- `multi_timeframe_agg_mean` (2/3 пар)
- `macd_extended_pca_pc1` (2/3 пар)
- `volume_agg_min` (2/3 пар)
- `ichimoku_agg_min` (2/3 пар)
- `sequence_patterns_agg_std` (2/3 пар)
- `time_pca_pc1` (2/3 пар)
- `ichimoku_agg_range` (2/3 пар)
- `swing_position_agg_min` (2/3 пар)
- `volume_pca_pc1` (2/3 пар)
- `time_agg_range` (2/3 пар)
- `momentum_agg_max` (2/3 пар)
- `returns_agg_min` (2/3 пар)

### Cluster 2 (6 пар)

**Пары:** 1INCH, AAVE, BTC, OP, XMR, XRP

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 18 шт):
- `time_pca_pc2` (6/6 пар)
- `volume_agg_min` (4/6 пар)
- `sequence_patterns_agg_min` (4/6 пар)
- `volume_pca_pc2` (4/6 пар)
- `sequence_patterns_agg_mean` (4/6 пар)
- `momentum_pca_pc1` (4/6 пар)
- `trend_agg_min` (3/6 пар)
- `returns_agg_max` (3/6 пар)
- `macd_extended_pca_pc1` (3/6 пар)
- `multi_timeframe_agg_min` (3/6 пар)
- `microstructure_pca_pc2` (3/6 пар)
- `momentum_agg_range` (3/6 пар)
- `regime_agg_mean` (3/6 пар)
- `volume_agg_max` (3/6 пар)
- `returns_agg_min` (3/6 пар)

### Cluster 3 (6 пар)

**Пары:** AVAX, BAND, DASH, TAO, TON, ZEC

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 16 шт):
- `macd_extended_agg_min` (5/6 пар)
- `volatility_agg_std` (5/6 пар)
- `macd_extended_agg_range` (4/6 пар)
- `volatility_pca_pc2` (4/6 пар)
- `swing_position_agg_range` (4/6 пар)
- `macd_extended_pca_pc1` (4/6 пар)
- `multi_timeframe_agg_min` (3/6 пар)
- `sequence_patterns_agg_mean` (3/6 пар)
- `multi_timeframe_pca_pc2` (3/6 пар)
- `microstructure_pca_pc2` (3/6 пар)
- `volume_agg_max` (3/6 пар)
- `regime_agg_mean` (3/6 пар)
- `returns_agg_std` (3/6 пар)
- `sequence_patterns_agg_range` (3/6 пар)
- `swing_position_agg_min` (3/6 пар)

### Cluster 4 (7 пар)

**Пары:** BCH, DOT, EGLD, FIL, LINK, POL, QTUM

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 11 шт):
- `time_pca_pc1` (6/7 пар)
- `time_agg_min` (5/7 пар)
- `macd_extended_pca_pc2` (5/7 пар)
- `volume_pca_pc1` (5/7 пар)
- `multi_timeframe_agg_mean` (5/7 пар)
- `trend_agg_range` (4/7 пар)
- `multi_timeframe_pca_pc1` (4/7 пар)
- `returns_agg_max` (4/7 пар)
- `multi_timeframe_agg_std` (4/7 пар)
- `multi_timeframe_pca_pc2` (4/7 пар)
- `volatility_agg_min` (4/7 пар)

### Cluster 5 (4 пар)

**Пары:** HBAR, IOTA, SOL, TRX

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 25 шт):
- `volume_agg_min` (4/4 пар)
- `trend_agg_min` (3/4 пар)
- `sequence_patterns_pca_pc2` (3/4 пар)
- `macd_extended_pca_pc2` (3/4 пар)
- `microstructure_pca_pc1` (3/4 пар)
- `regime_agg_min` (3/4 пар)
- `swing_position_agg_range` (3/4 пар)
- `microstructure_pca_pc2` (3/4 пар)
- `volume_agg_max` (3/4 пар)
- `multi_timeframe_pca_pc1` (2/4 пар)
- `returns_pca_pc2` (2/4 пар)
- `macd_extended_pca_pc1` (2/4 пар)
- `macd_extended_agg_range` (2/4 пар)
- `time_pca_pc1` (2/4 пар)
- `regime_pca_pc2` (2/4 пар)

### Cluster 6 (6 пар)

**Пары:** 1000SHIB, ADA, ARPA, ATOM, ENJ, XLM

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 19 шт):
- `returns_pca_pc2` (6/6 пар)
- `sequence_patterns_agg_mean` (5/6 пар)
- `macd_extended_agg_range` (4/6 пар)
- `regime_pca_pc2` (4/6 пар)
- `macd_extended_pca_pc1` (4/6 пар)
- `time_pca_pc1` (3/6 пар)
- `sequence_patterns_agg_range` (3/6 пар)
- `returns_agg_range` (3/6 пар)
- `swing_position_agg_range` (3/6 пар)
- `time_agg_range` (3/6 пар)
- `time_agg_min` (3/6 пар)
- `sequence_patterns_agg_std` (3/6 пар)
- `multi_timeframe_agg_min` (3/6 пар)
- `swing_position_agg_mean` (3/6 пар)
- `swing_position_agg_min` (3/6 пар)

### Cluster 7 (4 пар)

**Пары:** BNB, LTC, NEAR, SUSHI

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 21 шт):
- `sequence_patterns_pca_pc1` (4/4 пар)
- `returns_agg_min` (3/4 пар)
- `returns_agg_max` (3/4 пар)
- `returns_pca_pc2` (3/4 пар)
- `sequence_patterns_agg_range` (3/4 пар)
- `macd_extended_pca_pc2` (3/4 пар)
- `time_agg_min` (3/4 пар)
- `swing_position_pca_pc2` (3/4 пар)
- `trend_agg_max` (2/4 пар)
- `trend_pca_pc1` (2/4 пар)
- `sequence_patterns_pca_pc2` (2/4 пар)
- `returns_agg_range` (2/4 пар)
- `momentum_agg_range` (2/4 пар)
- `volatility_agg_mean` (2/4 пар)
- `regime_pca_pc1` (2/4 пар)
