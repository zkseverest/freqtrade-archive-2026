# Cluster analysis — ppr_short

- k=7, silhouette=0.075
- Silhouette curve: k=2:0.04, k=3:0.04, k=4:0.04, k=5:0.05, k=6:0.07, k=7:0.08

## Overlap анализ

- Средний Jaccard top-20 **внутри кластера**: **0.191**
- Средний Jaccard top-20 **между кластерами**: **0.172**
- Улучшение (within/between): **1.11×**

**Интерпретация:**
- < 1.3× → кластеризация бессмысленна, пары однородны
- 1.3-2.0× → слабая структура, можно но не нужно делать разные модели
- > 2.0× → ОСМЫСЛЕННО делать отдельную модель на кластер

## Состав кластеров

### Cluster 1 (6 пар)

**Пары:** ADA, BAND, BNB, ENJ, QTUM, TRX

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 18 шт):
- `macd_extended_agg_range` (6/6 пар)
- `volatility_pca_pc1` (4/6 пар)
- `multi_timeframe_pca_pc2` (4/6 пар)
- `volume_pca_pc2` (4/6 пар)
- `microstructure_agg_range` (3/6 пар)
- `time_agg_min` (3/6 пар)
- `volume_agg_min` (3/6 пар)
- `time_pca_pc1` (3/6 пар)
- `sequence_patterns_agg_range` (3/6 пар)
- `sequence_patterns_agg_mean` (3/6 пар)
- `macd_extended_agg_min` (3/6 пар)
- `macd_extended_pca_pc1` (3/6 пар)
- `regime_agg_max` (3/6 пар)
- `swing_position_agg_range` (3/6 пар)
- `returns_agg_mean` (3/6 пар)

### Cluster 2 (4 пар)

**Пары:** AVAX, DASH, DOT, FIL

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 21 шт):
- `sequence_patterns_pca_pc2` (4/4 пар)
- `multi_timeframe_agg_mean` (3/4 пар)
- `momentum_pca_pc1` (3/4 пар)
- `macd_extended_agg_min` (3/4 пар)
- `volatility_agg_range` (3/4 пар)
- `time_pca_pc2` (3/4 пар)
- `volatility_agg_min` (3/4 пар)
- `returns_pca_pc2` (3/4 пар)
- `returns_pca_pc1` (3/4 пар)
- `time_agg_min` (2/4 пар)
- `macd_extended_agg_range` (2/4 пар)
- `sequence_patterns_agg_std` (2/4 пар)
- `ichimoku_pca_pc2` (2/4 пар)
- `swing_position_agg_mean` (2/4 пар)
- `multi_timeframe_pca_pc2` (2/4 пар)

### Cluster 3 (3 пар)

**Пары:** 1000SHIB, OP, TON

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 11 шт):
- `microstructure_agg_range` (3/3 пар)
- `volatility_pca_pc2` (3/3 пар)
- `momentum_agg_range` (3/3 пар)
- `microstructure_pca_pc1` (2/3 пар)
- `microstructure_agg_min` (2/3 пар)
- `ichimoku_agg_range` (2/3 пар)
- `microstructure_agg_mean` (2/3 пар)
- `volatility_agg_min` (2/3 пар)
- `momentum_agg_max` (2/3 пар)
- `time_agg_min` (2/3 пар)
- `time_pca_pc2` (2/3 пар)

### Cluster 4 (3 пар)

**Пары:** DOGE, HBAR, POL

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 15 шт):
- `time_agg_min` (3/3 пар)
- `macd_extended_agg_min` (3/3 пар)
- `volume_pca_pc2` (3/3 пар)
- `volatility_agg_min` (3/3 пар)
- `trend_agg_min` (2/3 пар)
- `returns_agg_max` (2/3 пар)
- `regime_pca_pc2` (2/3 пар)
- `regime_agg_min` (2/3 пар)
- `volume_pca_pc1` (2/3 пар)
- `regime_agg_max` (2/3 пар)
- `volume_agg_max` (2/3 пар)
- `volatility_pca_pc2` (2/3 пар)
- `time_pca_pc1` (2/3 пар)
- `sequence_patterns_agg_mean` (2/3 пар)
- `sequence_patterns_pca_pc2` (2/3 пар)

### Cluster 5 (12 пар)

**Пары:** 1INCH, AAVE, ARPA, BCH, EGLD, ETH, LINK, LTC, NEAR, SOL, XLM, ZEC

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 9 шт):
- `regime_agg_min` (9/12 пар)
- `sequence_patterns_agg_mean` (8/12 пар)
- `ichimoku_pca_pc2` (7/12 пар)
- `sequence_patterns_agg_std` (7/12 пар)
- `sequence_patterns_pca_pc1` (7/12 пар)
- `volatility_agg_range` (6/12 пар)
- `trend_agg_min` (6/12 пар)
- `swing_position_agg_range` (6/12 пар)
- `returns_agg_range` (6/12 пар)

### Cluster 6 (3 пар)

**Пары:** SUI, SUSHI, TAO

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 16 шт):
- `microstructure_agg_max` (3/3 пар)
- `volume_pca_pc1` (3/3 пар)
- `time_agg_range` (3/3 пар)
- `microstructure_agg_range` (2/3 пар)
- `trend_pca_pc1` (2/3 пар)
- `returns_agg_min` (2/3 пар)
- `sequence_patterns_agg_mean` (2/3 пар)
- `sequence_patterns_agg_min` (2/3 пар)
- `returns_pca_pc1` (2/3 пар)
- `volume_agg_max` (2/3 пар)
- `momentum_agg_max` (2/3 пар)
- `trend_agg_range` (2/3 пар)
- `regime_pca_pc1` (2/3 пар)
- `macd_extended_agg_range` (2/3 пар)
- `volatility_agg_range` (2/3 пар)

### Cluster 7 (5 пар)

**Пары:** ATOM, BTC, IOTA, XMR, XRP

**Стабильные фичи кластера** (в топ-20 у ≥50% пар кластера, 9 шт):
- `trend_agg_min` (4/5 пар)
- `microstructure_agg_min` (4/5 пар)
- `macd_extended_pca_pc2` (4/5 пар)
- `returns_agg_std` (4/5 пар)
- `multi_timeframe_agg_min` (4/5 пар)
- `multi_timeframe_pca_pc1` (3/5 пар)
- `sequence_patterns_agg_range` (3/5 пар)
- `swing_position_agg_min` (3/5 пар)
- `returns_pca_pc2` (3/5 пар)
