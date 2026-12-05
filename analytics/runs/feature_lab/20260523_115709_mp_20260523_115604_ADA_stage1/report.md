# Feature Lab: mp_20260523_115604_ADA_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ADA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **28**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_agg_min` | 0.01325 | 0.0225 |
| 2 | `momentum_agg_max` | 0.00892 | 0.0004 |
| 3 | `regime_pca_pc2` | 0.00877 | 0.0349 |
| 4 | `swing_position_agg_range` | 0.00827 | 0.0106 |
| 5 | `macd_extended_pca_pc1` | 0.00655 | 0.0012 |
| 6 | `multi_timeframe_pca_pc2` | 0.00524 | 0.0172 |
| 7 | `regime_agg_mean` | 0.00518 | 0.0053 |
| 8 | `swing_position_agg_mean` | 0.00460 | 0.0106 |
| 9 | `microstructure_agg_min` | 0.00354 | 0.0101 |
| 10 | `volume_agg_max` | 0.00327 | 0.0077 |
| 11 | `ichimoku_pca_pc1` | 0.00325 | 0.0080 |
| 12 | `regime_agg_min` | 0.00289 | 0.0144 |
| 13 | `macd_extended_agg_min` | 0.00225 | 0.0086 |
| 14 | `volatility_agg_std` | 0.00199 | 0.0109 |
| 15 | `sequence_patterns_agg_std` | 0.00167 | 0.0000 |
| 16 | `multi_timeframe_pca_pc1` | 0.00160 | 0.0661 |
| 17 | `trend_agg_range` | 0.00114 | 0.0039 |
| 18 | `momentum_agg_range` | 0.00112 | 0.0120 |
| 19 | `macd_extended_agg_range` | 0.00103 | 0.0000 |
| 20 | `microstructure_pca_pc2` | 0.00103 | 0.0113 |
| 21 | `volatility_agg_min` | 0.00097 | 0.0320 |
| 22 | `regime_agg_max` | 0.00096 | 0.0063 |
| 23 | `multi_timeframe_agg_max` | 0.00081 | 0.4273 |
| 24 | `volume_agg_min` | 0.00081 | 0.0635 |
| 25 | `swing_position_pca_pc2` | 0.00079 | 0.0184 |
| 26 | `volatility_pca_pc1` | 0.00072 | 0.0219 |
| 27 | `sequence_patterns_pca_pc2` | 0.00068 | 0.0054 |
| 28 | `returns_agg_range` | 0.00058 | 0.0073 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility_pca_pc1` | 9.96 ⚠️ |
| `regime_pca_pc2` | 8.92 ⚠️ |
| `regime_agg_max` | 8.84 ⚠️ |
| `regime_agg_mean` | 8.52 ⚠️ |
| `volatility_agg_std` | 8.42 ⚠️ |
| `ichimoku_pca_pc1` | 6.97 ⚠️ |
| `multi_timeframe_pca_pc1` | 6.62 ⚠️ |
| `swing_position_agg_mean` | 5.76 ⚠️ |
| `multi_timeframe_agg_max` | 4.67 ✅ |
| `multi_timeframe_pca_pc2` | 4.61 ✅ |
| `swing_position_agg_range` | 4.60 ✅ |
| `macd_extended_agg_min` | 4.55 ✅ |
| `momentum_agg_max` | 3.83 ✅ |
| `swing_position_pca_pc2` | 3.67 ✅ |
| `volume_agg_max` | 3.36 ✅ |
| `microstructure_agg_min` | 2.91 ✅ |
| `momentum_agg_range` | 2.70 ✅ |
| `returns_agg_range` | 2.35 ✅ |
| `microstructure_pca_pc2` | 2.25 ✅ |
| `regime_agg_min` | 2.16 ✅ |
| `trend_agg_range` | 2.11 ✅ |
| `macd_extended_pca_pc1` | 1.93 ✅ |
| `volatility_agg_min` | 1.87 ✅ |
| `volume_agg_min` | 1.62 ✅ |
| `sequence_patterns_pca_pc2` | 1.48 ✅ |
| `macd_extended_agg_range` | 1.46 ✅ |
| `sequence_patterns_agg_std` | 1.43 ✅ |
| `time_agg_min` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=28, top_perm=0.01325, top_mi=0.4273, max_vif=9.96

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

![joint_regime_pca_pc2](plots/joint_regime_pca_pc2.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
