# Feature Lab: mp_20260523_115604_DOGE_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOGE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **26**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended_pca_pc1` | 0.01473 | 0.0140 |
| 2 | `volume_pca_pc1` | 0.00912 | 0.0000 |
| 3 | `sequence_patterns_agg_std` | 0.00877 | 0.0000 |
| 4 | `volume_agg_min` | 0.00598 | 0.0555 |
| 5 | `microstructure_pca_pc2` | 0.00587 | 0.0000 |
| 6 | `time_agg_range` | 0.00580 | 0.0284 |
| 7 | `ichimoku_agg_min` | 0.00569 | 0.0427 |
| 8 | `volatility_agg_mean` | 0.00458 | 0.0113 |
| 9 | `multi_timeframe_pca_pc2` | 0.00406 | 0.0019 |
| 10 | `ichimoku_agg_range` | 0.00373 | 0.0000 |
| 11 | `multi_timeframe_agg_mean` | 0.00360 | 0.0000 |
| 12 | `momentum_agg_max` | 0.00341 | 0.0476 |
| 13 | `swing_position_agg_min` | 0.00222 | 0.0000 |
| 14 | `returns_agg_range` | 0.00213 | 0.0145 |
| 15 | `time_pca_pc1` | 0.00199 | 0.0162 |
| 16 | `volume_pca_pc2` | 0.00175 | 0.0229 |
| 17 | `microstructure_agg_range` | 0.00154 | 0.0000 |
| 18 | `returns_agg_std` | 0.00142 | 0.0026 |
| 19 | `swing_position_pca_pc2` | 0.00120 | 0.0642 |
| 20 | `multi_timeframe_agg_min` | 0.00108 | 0.0510 |
| 21 | `sequence_patterns_agg_min` | 0.00101 | 0.0000 |
| 22 | `regime_agg_max` | 0.00093 | 0.0819 |
| 23 | `time_pca_pc2` | 0.00089 | 0.0000 |
| 24 | `macd_extended_pca_pc2` | 0.00085 | 0.0081 |
| 25 | `momentum_agg_min` | 0.00033 | 0.0339 |
| 26 | `sequence_patterns_agg_mean` | 0.00015 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_std` | 9.35 ⚠️ |
| `returns_agg_range` | 8.90 ⚠️ |
| `ichimoku_agg_min` | 8.60 ⚠️ |
| `multi_timeframe_pca_pc2` | 6.16 ⚠️ |
| `swing_position_agg_min` | 5.66 ⚠️ |
| `swing_position_pca_pc2` | 5.38 ⚠️ |
| `volume_pca_pc2` | 5.23 ⚠️ |
| `microstructure_pca_pc2` | 5.19 ⚠️ |
| `macd_extended_pca_pc2` | 4.89 ✅ |
| `momentum_agg_max` | 4.78 ✅ |
| `volatility_agg_mean` | 4.41 ✅ |
| `multi_timeframe_agg_mean` | 4.32 ✅ |
| `ichimoku_agg_range` | 4.10 ✅ |
| `macd_extended_pca_pc1` | 3.94 ✅ |
| `sequence_patterns_agg_mean` | 2.81 ✅ |
| `microstructure_agg_range` | 2.80 ✅ |
| `time_agg_range` | 2.69 ✅ |
| `sequence_patterns_agg_min` | 2.63 ✅ |
| `regime_agg_max` | 2.38 ✅ |
| `time_pca_pc2` | 2.37 ✅ |
| `time_pca_pc1` | 2.30 ✅ |
| `momentum_agg_min` | 2.29 ✅ |
| `multi_timeframe_agg_min` | 2.20 ✅ |
| `volume_pca_pc1` | 1.77 ✅ |
| `sequence_patterns_agg_std` | 1.76 ✅ |
| `volume_agg_min` | 1.43 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.01473, top_mi=0.0819, max_vif=9.35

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

![joint_macd_extended_pca_pc1](plots/joint_macd_extended_pca_pc1.png)

![joint_sequence_patterns_agg_std](plots/joint_sequence_patterns_agg_std.png)

![joint_volume_pca_pc1](plots/joint_volume_pca_pc1.png)
