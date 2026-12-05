# Feature Lab: mp_20260523_115604_BNB_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BNB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **68**
- After MI top-N: **68**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns_agg_std` | 0.01680 | 0.0000 |
| 2 | `momentum_agg_range` | 0.01516 | 0.0000 |
| 3 | `sequence_patterns_pca_pc2` | 0.01406 | 0.0090 |
| 4 | `sequence_patterns_pca_pc1` | 0.01381 | 0.0000 |
| 5 | `microstructure_agg_max` | 0.01341 | 0.0365 |
| 6 | `returns_pca_pc2` | 0.01097 | 0.0275 |
| 7 | `time_agg_range` | 0.01068 | 0.0093 |
| 8 | `sequence_patterns_agg_range` | 0.01056 | 0.0098 |
| 9 | `macd_extended_pca_pc2` | 0.00748 | 0.0377 |
| 10 | `ichimoku_pca_pc2` | 0.00666 | 0.0316 |
| 11 | `sequence_patterns_agg_mean` | 0.00658 | 0.0355 |
| 12 | `returns_agg_range` | 0.00499 | 0.0000 |
| 13 | `momentum_agg_max` | 0.00451 | 0.0292 |
| 14 | `trend_agg_max` | 0.00335 | 0.0226 |
| 15 | `volatility_agg_max` | 0.00259 | 0.0185 |
| 16 | `time_pca_pc1` | 0.00231 | 0.0000 |
| 17 | `microstructure_agg_range` | 0.00218 | 0.0239 |
| 18 | `regime_agg_std` | 0.00200 | 0.0210 |
| 19 | `multi_timeframe_pca_pc1` | 0.00187 | 0.0000 |
| 20 | `multi_timeframe_agg_min` | 0.00164 | 0.0356 |
| 21 | `volatility_pca_pc2` | 0.00122 | 0.0139 |
| 22 | `volume_agg_max` | 0.00100 | 0.0645 |
| 23 | `macd_extended_agg_range` | 0.00097 | 0.1171 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `sequence_patterns_pca_pc1` | 7.62 ⚠️ |
| `sequence_patterns_agg_mean` | 5.83 ⚠️ |
| `multi_timeframe_pca_pc1` | 5.53 ⚠️ |
| `microstructure_agg_range` | 4.60 ✅ |
| `momentum_agg_max` | 4.08 ✅ |
| `volatility_pca_pc2` | 3.97 ✅ |
| `sequence_patterns_agg_std` | 3.70 ✅ |
| `sequence_patterns_agg_range` | 3.68 ✅ |
| `microstructure_agg_max` | 3.31 ✅ |
| `multi_timeframe_agg_min` | 3.23 ✅ |
| `trend_agg_max` | 2.56 ✅ |
| `volatility_agg_max` | 2.56 ✅ |
| `regime_agg_std` | 2.54 ✅ |
| `macd_extended_pca_pc2` | 2.42 ✅ |
| `returns_agg_range` | 2.25 ✅ |
| `sequence_patterns_pca_pc2` | 2.21 ✅ |
| `momentum_agg_range` | 1.98 ✅ |
| `returns_pca_pc2` | 1.81 ✅ |
| `ichimoku_pca_pc2` | 1.68 ✅ |
| `macd_extended_agg_range` | 1.66 ✅ |
| `volume_agg_max` | 1.44 ✅ |
| `time_agg_range` | 1.43 ✅ |
| `time_pca_pc1` | 1.43 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.01680, top_mi=0.1171, max_vif=7.62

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

![joint_momentum_agg_range](plots/joint_momentum_agg_range.png)

![joint_sequence_patterns_agg_std](plots/joint_sequence_patterns_agg_std.png)

![joint_sequence_patterns_pca_pc2](plots/joint_sequence_patterns_pca_pc2.png)
