# Feature Lab: mp_20260523_115604_POL_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `POL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_agg_min` | 0.01362 | 0.0470 |
| 2 | `multi_timeframe_agg_mean` | 0.00877 | 0.0356 |
| 3 | `ichimoku_pca_pc1` | 0.00821 | 0.0062 |
| 4 | `swing_position_agg_std` | 0.00817 | 0.0174 |
| 5 | `time_agg_min` | 0.00605 | 0.0208 |
| 6 | `volatility_agg_range` | 0.00281 | 0.0066 |
| 7 | `multi_timeframe_pca_pc1` | 0.00268 | 0.0894 |
| 8 | `macd_extended_agg_min` | 0.00267 | 0.0000 |
| 9 | `microstructure_agg_range` | 0.00238 | 0.0100 |
| 10 | `multi_timeframe_agg_max` | 0.00201 | 0.4033 |
| 11 | `volume_pca_pc2` | 0.00165 | 0.0105 |
| 12 | `time_agg_range` | 0.00110 | 0.0237 |
| 13 | `regime_agg_max` | 0.00103 | 0.0184 |
| 14 | `sequence_patterns_pca_pc2` | 0.00094 | 0.0043 |
| 15 | `momentum_agg_max` | 0.00037 | 0.0064 |
| 16 | `returns_pca_pc2` | 0.00033 | 0.0079 |
| 17 | `multi_timeframe_agg_min` | 0.00031 | 0.1247 |
| 18 | `microstructure_agg_mean` | 0.00015 | 0.0143 |
| 19 | `momentum_agg_range` | 0.00015 | 0.0021 |
| 20 | `sequence_patterns_pca_pc1` | 0.00008 | 0.0000 |
| 21 | `swing_position_agg_min` | 0.00003 | 0.0194 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_max` | 7.80 ⚠️ |
| `ichimoku_pca_pc1` | 7.70 ⚠️ |
| `multi_timeframe_agg_mean` | 5.37 ⚠️ |
| `multi_timeframe_pca_pc1` | 4.90 ✅ |
| `volume_pca_pc2` | 4.37 ✅ |
| `swing_position_agg_min` | 3.98 ✅ |
| `macd_extended_agg_min` | 3.38 ✅ |
| `momentum_agg_max` | 3.33 ✅ |
| `multi_timeframe_agg_min` | 3.11 ✅ |
| `sequence_patterns_pca_pc1` | 2.96 ✅ |
| `microstructure_agg_mean` | 2.40 ✅ |
| `momentum_agg_range` | 2.24 ✅ |
| `volatility_agg_range` | 2.14 ✅ |
| `regime_agg_max` | 2.05 ✅ |
| `swing_position_agg_std` | 1.99 ✅ |
| `sequence_patterns_pca_pc2` | 1.52 ✅ |
| `returns_pca_pc2` | 1.51 ✅ |
| `microstructure_agg_range` | 1.47 ✅ |
| `volume_agg_min` | 1.26 ✅ |
| `time_agg_min` | 1.07 ✅ |
| `time_agg_range` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01362, top_mi=0.4033, max_vif=7.80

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

![joint_ichimoku_pca_pc1](plots/joint_ichimoku_pca_pc1.png)

![joint_multi_timeframe_agg_mean](plots/joint_multi_timeframe_agg_mean.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
