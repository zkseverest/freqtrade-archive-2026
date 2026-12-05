# Feature Lab: mp_20260523_115604_FIL_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `FIL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_pca_pc1` | 0.01711 | 0.0154 |
| 2 | `multi_timeframe_agg_range` | 0.01604 | 0.1040 |
| 3 | `macd_extended_pca_pc2` | 0.01011 | 0.0000 |
| 4 | `regime_agg_min` | 0.00918 | 0.0356 |
| 5 | `microstructure_agg_max` | 0.00853 | 0.0000 |
| 6 | `momentum_agg_range` | 0.00847 | 0.0126 |
| 7 | `sequence_patterns_agg_std` | 0.00786 | 0.0141 |
| 8 | `sequence_patterns_agg_range` | 0.00613 | 0.0000 |
| 9 | `multi_timeframe_agg_mean` | 0.00545 | 0.0000 |
| 10 | `trend_agg_range` | 0.00540 | 0.0000 |
| 11 | `returns_agg_std` | 0.00512 | 0.0172 |
| 12 | `time_agg_min` | 0.00501 | 0.0000 |
| 13 | `regime_agg_max` | 0.00487 | 0.0260 |
| 14 | `sequence_patterns_agg_min` | 0.00474 | 0.0485 |
| 15 | `multi_timeframe_pca_pc1` | 0.00441 | 0.0629 |
| 16 | `volume_pca_pc1` | 0.00433 | 0.0225 |
| 17 | `time_pca_pc2` | 0.00432 | 0.0000 |
| 18 | `macd_extended_agg_min` | 0.00300 | 0.0110 |
| 19 | `returns_agg_min` | 0.00259 | 0.0000 |
| 20 | `macd_extended_agg_range` | 0.00242 | 0.0000 |
| 21 | `volume_agg_min` | 0.00206 | 0.0292 |
| 22 | `volatility_pca_pc2` | 0.00180 | 0.0000 |
| 23 | `swing_position_pca_pc2` | 0.00130 | 0.0090 |
| 24 | `swing_position_agg_range` | 0.00059 | 0.0000 |
| 25 | `microstructure_pca_pc1` | 0.00013 | 0.0328 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_min` | 9.98 ⚠️ |
| `multi_timeframe_agg_range` | 9.25 ⚠️ |
| `volatility_pca_pc2` | 8.63 ⚠️ |
| `macd_extended_agg_min` | 8.30 ⚠️ |
| `multi_timeframe_agg_mean` | 6.08 ⚠️ |
| `multi_timeframe_pca_pc1` | 5.63 ⚠️ |
| `macd_extended_pca_pc2` | 5.42 ⚠️ |
| `microstructure_pca_pc1` | 4.63 ✅ |
| `microstructure_agg_max` | 3.94 ✅ |
| `swing_position_pca_pc2` | 3.79 ✅ |
| `returns_agg_std` | 3.67 ✅ |
| `sequence_patterns_agg_std` | 3.33 ✅ |
| `sequence_patterns_agg_range` | 3.26 ✅ |
| `swing_position_agg_range` | 3.07 ✅ |
| `trend_agg_range` | 2.99 ✅ |
| `regime_agg_max` | 2.50 ✅ |
| `momentum_agg_range` | 2.25 ✅ |
| `sequence_patterns_agg_min` | 2.06 ✅ |
| `volume_pca_pc1` | 1.76 ✅ |
| `regime_agg_min` | 1.71 ✅ |
| `volume_agg_min` | 1.52 ✅ |
| `macd_extended_agg_range` | 1.52 ✅ |
| `time_pca_pc1` | 1.44 ✅ |
| `time_pca_pc2` | 1.29 ✅ |
| `time_agg_min` | 1.27 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.01711, top_mi=0.1040, max_vif=9.98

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

![joint_macd_extended_pca_pc2](plots/joint_macd_extended_pca_pc2.png)

![joint_multi_timeframe_agg_range](plots/joint_multi_timeframe_agg_range.png)

![joint_time_pca_pc1](plots/joint_time_pca_pc1.png)
