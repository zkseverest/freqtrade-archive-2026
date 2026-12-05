# Feature Lab: mp_20260523_115604_XRP_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **26**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum_agg_max` | 0.01243 | 0.0149 |
| 2 | `multi_timeframe_agg_std` | 0.00876 | 0.2825 |
| 3 | `time_agg_range` | 0.00686 | 0.0225 |
| 4 | `regime_agg_min` | 0.00564 | 0.0252 |
| 5 | `multi_timeframe_agg_range` | 0.00498 | 0.4316 |
| 6 | `multi_timeframe_agg_min` | 0.00428 | 0.1354 |
| 7 | `microstructure_agg_mean` | 0.00283 | 0.0179 |
| 8 | `volume_agg_max` | 0.00257 | 0.0251 |
| 9 | `time_pca_pc1` | 0.00253 | 0.0113 |
| 10 | `volume_pca_pc2` | 0.00235 | 0.0000 |
| 11 | `ichimoku_agg_range` | 0.00214 | 0.0079 |
| 12 | `volatility_pca_pc1` | 0.00174 | 0.0218 |
| 13 | `regime_agg_max` | 0.00165 | 0.0015 |
| 14 | `returns_agg_range` | 0.00147 | 0.0000 |
| 15 | `volatility_pca_pc2` | 0.00140 | 0.0000 |
| 16 | `sequence_patterns_pca_pc2` | 0.00134 | 0.0074 |
| 17 | `returns_agg_std` | 0.00131 | 0.0047 |
| 18 | `regime_agg_mean` | 0.00108 | 0.0102 |
| 19 | `sequence_patterns_agg_mean` | 0.00092 | 0.0030 |
| 20 | `swing_position_agg_std` | 0.00058 | 0.0158 |
| 21 | `volume_pca_pc1` | 0.00052 | 0.0009 |
| 22 | `volume_agg_min` | 0.00037 | 0.0009 |
| 23 | `trend_agg_max` | 0.00015 | 0.0000 |
| 24 | `sequence_patterns_agg_range` | 0.00009 | 0.0165 |
| 25 | `microstructure_pca_pc2` | 0.00007 | 0.0000 |
| 26 | `returns_pca_pc2` | 0.00003 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_range` | 9.12 ⚠️ |
| `returns_agg_std` | 8.47 ⚠️ |
| `multi_timeframe_agg_std` | 8.34 ⚠️ |
| `returns_agg_range` | 7.42 ⚠️ |
| `regime_agg_mean` | 7.18 ⚠️ |
| `regime_agg_max` | 7.07 ⚠️ |
| `volatility_pca_pc2` | 5.69 ⚠️ |
| `volume_pca_pc2` | 5.35 ⚠️ |
| `momentum_agg_max` | 3.60 ✅ |
| `microstructure_agg_mean` | 3.47 ✅ |
| `microstructure_pca_pc2` | 3.37 ✅ |
| `sequence_patterns_pca_pc2` | 2.25 ✅ |
| `trend_agg_max` | 1.85 ✅ |
| `volume_pca_pc1` | 1.75 ✅ |
| `volatility_pca_pc1` | 1.72 ✅ |
| `multi_timeframe_agg_min` | 1.68 ✅ |
| `ichimoku_agg_range` | 1.56 ✅ |
| `swing_position_agg_std` | 1.49 ✅ |
| `time_pca_pc1` | 1.47 ✅ |
| `sequence_patterns_agg_mean` | 1.45 ✅ |
| `volume_agg_max` | 1.42 ✅ |
| `returns_pca_pc2` | 1.42 ✅ |
| `time_agg_range` | 1.41 ✅ |
| `sequence_patterns_agg_range` | 1.29 ✅ |
| `volume_agg_min` | 1.29 ✅ |
| `regime_agg_min` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.01243, top_mi=0.4316, max_vif=9.12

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

![joint_momentum_agg_max](plots/joint_momentum_agg_max.png)

![joint_multi_timeframe_agg_std](plots/joint_multi_timeframe_agg_std.png)

![joint_time_agg_range](plots/joint_time_agg_range.png)
