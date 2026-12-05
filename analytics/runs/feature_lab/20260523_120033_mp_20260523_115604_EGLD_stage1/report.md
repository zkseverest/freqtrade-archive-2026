# Feature Lab: mp_20260523_115604_EGLD_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `EGLD/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended_agg_range` | 0.00791 | 0.0000 |
| 2 | `momentum_agg_max` | 0.00702 | 0.0138 |
| 3 | `volume_agg_min` | 0.00638 | 0.0583 |
| 4 | `microstructure_agg_mean` | 0.00575 | 0.0105 |
| 5 | `multi_timeframe_pca_pc2` | 0.00572 | 0.0129 |
| 6 | `microstructure_agg_max` | 0.00544 | 0.0017 |
| 7 | `swing_position_agg_range` | 0.00500 | 0.0018 |
| 8 | `volume_pca_pc2` | 0.00483 | 0.0050 |
| 9 | `trend_agg_range` | 0.00317 | 0.0110 |
| 10 | `sequence_patterns_agg_mean` | 0.00263 | 0.0154 |
| 11 | `swing_position_agg_min` | 0.00237 | 0.0018 |
| 12 | `multi_timeframe_pca_pc1` | 0.00216 | 0.0774 |
| 13 | `time_agg_min` | 0.00182 | 0.0165 |
| 14 | `volume_pca_pc1` | 0.00177 | 0.0000 |
| 15 | `microstructure_pca_pc2` | 0.00087 | 0.0032 |
| 16 | `ichimoku_pca_pc1` | 0.00074 | 0.0083 |
| 17 | `volume_agg_max` | 0.00072 | 0.0023 |
| 18 | `returns_pca_pc2` | 0.00071 | 0.0000 |
| 19 | `multi_timeframe_agg_min` | 0.00063 | 0.0949 |
| 20 | `momentum_agg_range` | 0.00047 | 0.0011 |
| 21 | `volatility_agg_range` | 0.00031 | 0.0037 |
| 22 | `multi_timeframe_agg_range` | 0.00023 | 0.3997 |
| 23 | `macd_extended_agg_min` | 0.00005 | 0.0010 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_pca_pc1` | 7.92 ⚠️ |
| `microstructure_agg_mean` | 5.52 ⚠️ |
| `multi_timeframe_agg_range` | 5.52 ⚠️ |
| `multi_timeframe_pca_pc1` | 4.71 ✅ |
| `volume_pca_pc2` | 4.57 ✅ |
| `macd_extended_agg_min` | 3.82 ✅ |
| `microstructure_agg_max` | 3.63 ✅ |
| `swing_position_agg_min` | 3.39 ✅ |
| `multi_timeframe_agg_min` | 3.25 ✅ |
| `momentum_agg_max` | 2.82 ✅ |
| `multi_timeframe_pca_pc2` | 2.76 ✅ |
| `volatility_agg_range` | 2.66 ✅ |
| `microstructure_pca_pc2` | 2.40 ✅ |
| `swing_position_agg_range` | 1.67 ✅ |
| `trend_agg_range` | 1.63 ✅ |
| `momentum_agg_range` | 1.47 ✅ |
| `volume_agg_min` | 1.46 ✅ |
| `returns_pca_pc2` | 1.41 ✅ |
| `sequence_patterns_agg_mean` | 1.40 ✅ |
| `macd_extended_agg_range` | 1.35 ✅ |
| `volume_pca_pc1` | 1.25 ✅ |
| `time_agg_min` | 1.05 ✅ |
| `volume_agg_max` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.00791, top_mi=0.3997, max_vif=7.92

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

![joint_momentum_agg_max](plots/joint_momentum_agg_max.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
