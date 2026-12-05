# Feature Lab: mp_20260523_115604_ADA_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ADA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended_agg_range` | 0.02617 | 0.0130 |
| 2 | `time_pca_pc1` | 0.01471 | 0.0156 |
| 3 | `microstructure_agg_range` | 0.01138 | 0.0309 |
| 4 | `sequence_patterns_agg_mean` | 0.01028 | 0.0413 |
| 5 | `sequence_patterns_agg_range` | 0.00830 | 0.0346 |
| 6 | `ichimoku_pca_pc1` | 0.00663 | 0.0960 |
| 7 | `multi_timeframe_agg_mean` | 0.00518 | 0.0153 |
| 8 | `macd_extended_agg_min` | 0.00451 | 0.0341 |
| 9 | `time_agg_min` | 0.00397 | 0.0285 |
| 10 | `volatility_pca_pc1` | 0.00363 | 0.0000 |
| 11 | `ichimoku_pca_pc2` | 0.00350 | 0.0271 |
| 12 | `volatility_agg_range` | 0.00251 | 0.0014 |
| 13 | `multi_timeframe_pca_pc2` | 0.00228 | 0.0636 |
| 14 | `sequence_patterns_pca_pc1` | 0.00179 | 0.0179 |
| 15 | `volume_agg_min` | 0.00171 | 0.0098 |
| 16 | `returns_agg_max` | 0.00154 | 0.0381 |
| 17 | `sequence_patterns_agg_min` | 0.00148 | 0.0027 |
| 18 | `multi_timeframe_agg_range` | 0.00129 | 0.0248 |
| 19 | `sequence_patterns_agg_std` | 0.00107 | 0.0119 |
| 20 | `macd_extended_pca_pc2` | 0.00085 | 0.0000 |
| 21 | `returns_agg_std` | 0.00057 | 0.0000 |
| 22 | `returns_pca_pc2` | 0.00042 | 0.0304 |
| 23 | `trend_agg_min` | 0.00037 | 0.0195 |
| 24 | `regime_pca_pc1` | 0.00026 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_pca_pc1` | 9.75 ⚠️ |
| `returns_agg_max` | 8.23 ⚠️ |
| `volatility_pca_pc1` | 8.09 ⚠️ |
| `macd_extended_agg_min` | 7.39 ⚠️ |
| `sequence_patterns_pca_pc1` | 7.37 ⚠️ |
| `multi_timeframe_agg_range` | 6.74 ⚠️ |
| `multi_timeframe_pca_pc2` | 6.01 ⚠️ |
| `sequence_patterns_agg_min` | 5.61 ⚠️ |
| `sequence_patterns_agg_std` | 4.78 ✅ |
| `multi_timeframe_agg_mean` | 4.66 ✅ |
| `macd_extended_pca_pc2` | 3.95 ✅ |
| `volatility_agg_range` | 3.88 ✅ |
| `sequence_patterns_agg_range` | 3.75 ✅ |
| `returns_agg_std` | 2.93 ✅ |
| `trend_agg_min` | 2.69 ✅ |
| `regime_pca_pc1` | 2.38 ✅ |
| `microstructure_agg_range` | 2.16 ✅ |
| `returns_pca_pc2` | 1.80 ✅ |
| `sequence_patterns_agg_mean` | 1.79 ✅ |
| `macd_extended_agg_range` | 1.61 ✅ |
| `ichimoku_pca_pc2` | 1.59 ✅ |
| `volume_agg_min` | 1.35 ✅ |
| `time_agg_min` | 1.28 ✅ |
| `time_pca_pc1` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02617, top_mi=0.0960, max_vif=9.75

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

![joint_macd_extended_agg_range](plots/joint_macd_extended_agg_range.png)

![joint_microstructure_agg_range](plots/joint_microstructure_agg_range.png)

![joint_time_pca_pc1](plots/joint_time_pca_pc1.png)
