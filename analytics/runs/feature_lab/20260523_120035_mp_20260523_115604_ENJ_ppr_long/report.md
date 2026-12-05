# Feature Lab: mp_20260523_115604_ENJ_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ENJ/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns_agg_mean` | 0.04413 | 0.0133 |
| 2 | `ichimoku_pca_pc2` | 0.02928 | 0.0387 |
| 3 | `macd_extended_pca_pc1` | 0.02431 | 0.0000 |
| 4 | `returns_pca_pc2` | 0.02165 | 0.0000 |
| 5 | `multi_timeframe_pca_pc2` | 0.01281 | 0.0377 |
| 6 | `macd_extended_agg_range` | 0.01164 | 0.0453 |
| 7 | `returns_agg_std` | 0.00967 | 0.0511 |
| 8 | `microstructure_agg_range` | 0.00864 | 0.0000 |
| 9 | `sequence_patterns_agg_std` | 0.00849 | 0.0000 |
| 10 | `regime_pca_pc1` | 0.00696 | 0.0889 |
| 11 | `multi_timeframe_agg_min` | 0.00646 | 0.0000 |
| 12 | `ichimoku_agg_min` | 0.00619 | 0.0545 |
| 13 | `returns_agg_range` | 0.00573 | 0.0424 |
| 14 | `regime_pca_pc2` | 0.00512 | 0.0220 |
| 15 | `time_pca_pc1` | 0.00376 | 0.0457 |
| 16 | `swing_position_agg_range` | 0.00341 | 0.0000 |
| 17 | `ichimoku_agg_max` | 0.00281 | 0.0132 |
| 18 | `time_agg_range` | 0.00231 | 0.0474 |
| 19 | `volatility_agg_max` | 0.00162 | 0.0306 |
| 20 | `volatility_agg_min` | 0.00155 | 0.0334 |
| 21 | `macd_extended_agg_min` | 0.00067 | 0.0029 |
| 22 | `swing_position_agg_min` | 0.00045 | 0.0116 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_range` | 6.40 ⚠️ |
| `returns_agg_std` | 6.26 ⚠️ |
| `ichimoku_agg_min` | 6.11 ⚠️ |
| `swing_position_agg_min` | 4.53 ✅ |
| `multi_timeframe_pca_pc2` | 3.71 ✅ |
| `regime_pca_pc1` | 3.65 ✅ |
| `regime_pca_pc2` | 3.54 ✅ |
| `macd_extended_agg_min` | 3.27 ✅ |
| `ichimoku_agg_max` | 3.24 ✅ |
| `volatility_agg_max` | 2.87 ✅ |
| `ichimoku_pca_pc2` | 2.14 ✅ |
| `multi_timeframe_agg_min` | 1.99 ✅ |
| `returns_pca_pc2` | 1.88 ✅ |
| `sequence_patterns_agg_mean` | 1.82 ✅ |
| `macd_extended_agg_range` | 1.73 ✅ |
| `macd_extended_pca_pc1` | 1.66 ✅ |
| `sequence_patterns_agg_std` | 1.61 ✅ |
| `microstructure_agg_range` | 1.57 ✅ |
| `swing_position_agg_range` | 1.53 ✅ |
| `time_agg_range` | 1.38 ✅ |
| `time_pca_pc1` | 1.33 ✅ |
| `volatility_agg_min` | 1.31 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.04413, top_mi=0.0889, max_vif=6.40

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

![joint_ichimoku_pca_pc2](plots/joint_ichimoku_pca_pc2.png)

![joint_macd_extended_pca_pc1](plots/joint_macd_extended_pca_pc1.png)

![joint_sequence_patterns_agg_mean](plots/joint_sequence_patterns_agg_mean.png)
