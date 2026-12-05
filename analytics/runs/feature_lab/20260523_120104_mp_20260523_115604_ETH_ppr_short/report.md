# Feature Lab: mp_20260523_115604_ETH_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns_agg_mean` | 0.01474 | 0.0000 |
| 2 | `sequence_patterns_agg_std` | 0.01094 | 0.0376 |
| 3 | `volatility_agg_min` | 0.01062 | 0.0824 |
| 4 | `time_agg_min` | 0.01032 | 0.0106 |
| 5 | `microstructure_agg_max` | 0.00970 | 0.0000 |
| 6 | `time_agg_range` | 0.00638 | 0.0000 |
| 7 | `macd_extended_pca_pc1` | 0.00596 | 0.0000 |
| 8 | `macd_extended_agg_min` | 0.00502 | 0.0000 |
| 9 | `trend_agg_range` | 0.00501 | 0.0099 |
| 10 | `trend_agg_mean` | 0.00489 | 0.0198 |
| 11 | `returns_pca_pc2` | 0.00459 | 0.0455 |
| 12 | `ichimoku_pca_pc2` | 0.00425 | 0.0439 |
| 13 | `multi_timeframe_pca_pc2` | 0.00395 | 0.0000 |
| 14 | `volatility_agg_range` | 0.00349 | 0.0000 |
| 15 | `momentum_pca_pc1` | 0.00307 | 0.0000 |
| 16 | `swing_position_pca_pc2` | 0.00238 | 0.0000 |
| 17 | `macd_extended_agg_range` | 0.00135 | 0.0000 |
| 18 | `returns_agg_range` | 0.00130 | 0.0454 |
| 19 | `ichimoku_agg_min` | 0.00126 | 0.0083 |
| 20 | `sequence_patterns_agg_range` | 0.00125 | 0.0000 |
| 21 | `multi_timeframe_pca_pc1` | 0.00089 | 0.0588 |
| 22 | `multi_timeframe_agg_min` | 0.00029 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend_agg_mean` | 8.39 ⚠️ |
| `momentum_pca_pc1` | 6.19 ⚠️ |
| `swing_position_pca_pc2` | 5.61 ⚠️ |
| `ichimoku_agg_min` | 5.21 ⚠️ |
| `multi_timeframe_pca_pc1` | 5.06 ⚠️ |
| `volatility_agg_range` | 4.09 ✅ |
| `trend_agg_range` | 3.90 ✅ |
| `sequence_patterns_agg_std` | 3.42 ✅ |
| `sequence_patterns_agg_range` | 3.34 ✅ |
| `returns_agg_range` | 3.29 ✅ |
| `multi_timeframe_agg_min` | 3.10 ✅ |
| `macd_extended_pca_pc1` | 3.04 ✅ |
| `volatility_agg_min` | 2.93 ✅ |
| `microstructure_agg_max` | 2.70 ✅ |
| `ichimoku_pca_pc2` | 2.62 ✅ |
| `multi_timeframe_pca_pc2` | 2.60 ✅ |
| `macd_extended_agg_range` | 2.23 ✅ |
| `macd_extended_agg_min` | 2.05 ✅ |
| `returns_pca_pc2` | 1.95 ✅ |
| `sequence_patterns_agg_mean` | 1.38 ✅ |
| `time_agg_range` | 1.21 ✅ |
| `time_agg_min` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.01474, top_mi=0.0824, max_vif=8.39

**Next steps:**
- Передать selected_features.yaml в Model Lab
- Зафиксировать список фич и таргет в FreqAI стратегии
- Запустить walk-forward валидацию

## Visualizations

### Funnel
![Funnel](plots/01_funnel.png)

### Group survival
![Group survival](plots/02_group_survival.png)

### Correlation before pruning
![Correlation before pruning](plots/03_corr_before.png)

### Correlation after pruning
![Correlation after pruning](plots/04_corr_after.png)

### Cluster map (multicollinearity)
![Cluster map (multicollinearity)](plots/05_clustermap.png)

### PCA projection
![PCA projection](plots/06_pca.png)

### Mutual Information top-30
![Mutual Information top-30](plots/07_mi_top.png)

### Permutation importance top-30
![Permutation importance top-30](plots/08_perm_top.png)

### MI vs Permutation
![MI vs Permutation](plots/09_mi_vs_perm.png)

### VIF
![VIF](plots/10_vif.png)

### Features time series
![Features time series](plots/11_features_timeseries.png)

### Feature vs Target (hexbin)

![joint_sequence_patterns_agg_mean](plots/joint_sequence_patterns_agg_mean.png)

![joint_sequence_patterns_agg_std](plots/joint_sequence_patterns_agg_std.png)

![joint_volatility_agg_min](plots/joint_volatility_agg_min.png)
