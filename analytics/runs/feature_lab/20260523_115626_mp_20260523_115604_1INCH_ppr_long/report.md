# Feature Lab: mp_20260523_115604_1INCH_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1INCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **67**
- After MI top-N: **67**
- After permutation importance: **27**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position_pca_pc2` | 0.01645 | 0.0872 |
| 2 | `time_pca_pc2` | 0.01538 | 0.0103 |
| 3 | `macd_extended_pca_pc1` | 0.01328 | 0.1695 |
| 4 | `macd_extended_pca_pc2` | 0.01161 | 0.0405 |
| 5 | `regime_agg_mean` | 0.00922 | 0.0355 |
| 6 | `returns_agg_range` | 0.00706 | 0.0220 |
| 7 | `sequence_patterns_agg_min` | 0.00572 | 0.0157 |
| 8 | `volume_pca_pc2` | 0.00568 | 0.0000 |
| 9 | `momentum_agg_range` | 0.00540 | 0.0000 |
| 10 | `returns_agg_std` | 0.00530 | 0.0482 |
| 11 | `volatility_agg_std` | 0.00474 | 0.0190 |
| 12 | `multi_timeframe_agg_std` | 0.00430 | 0.0000 |
| 13 | `volume_agg_min` | 0.00371 | 0.0000 |
| 14 | `volume_agg_max` | 0.00329 | 0.0038 |
| 15 | `microstructure_pca_pc2` | 0.00262 | 0.0000 |
| 16 | `multi_timeframe_agg_min` | 0.00252 | 0.0221 |
| 17 | `trend_agg_min` | 0.00244 | 0.0679 |
| 18 | `swing_position_agg_std` | 0.00211 | 0.0784 |
| 19 | `returns_pca_pc1` | 0.00131 | 0.0297 |
| 20 | `sequence_patterns_agg_std` | 0.00103 | 0.0000 |
| 21 | `sequence_patterns_agg_mean` | 0.00100 | 0.0169 |
| 22 | `macd_extended_agg_range` | 0.00073 | 0.0511 |
| 23 | `microstructure_pca_pc1` | 0.00069 | 0.0025 |
| 24 | `regime_pca_pc2` | 0.00039 | 0.0000 |
| 25 | `ichimoku_agg_max` | 0.00016 | 0.0000 |
| 26 | `time_agg_min` | 0.00015 | 0.0499 |
| 27 | `regime_agg_min` | 0.00004 | 0.0057 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_range` | 7.44 ⚠️ |
| `microstructure_pca_pc1` | 7.36 ⚠️ |
| `returns_agg_std` | 6.87 ⚠️ |
| `microstructure_pca_pc2` | 6.35 ⚠️ |
| `multi_timeframe_agg_std` | 5.76 ⚠️ |
| `returns_pca_pc1` | 5.36 ⚠️ |
| `regime_pca_pc2` | 5.29 ⚠️ |
| `volume_pca_pc2` | 4.79 ✅ |
| `ichimoku_agg_max` | 4.10 ✅ |
| `macd_extended_pca_pc2` | 3.84 ✅ |
| `swing_position_pca_pc2` | 3.74 ✅ |
| `volatility_agg_std` | 3.69 ✅ |
| `macd_extended_pca_pc1` | 3.62 ✅ |
| `trend_agg_min` | 3.19 ✅ |
| `regime_agg_mean` | 3.14 ✅ |
| `sequence_patterns_agg_mean` | 2.94 ✅ |
| `sequence_patterns_agg_min` | 2.81 ✅ |
| `momentum_agg_range` | 2.43 ✅ |
| `volume_agg_max` | 2.42 ✅ |
| `sequence_patterns_agg_std` | 2.36 ✅ |
| `swing_position_agg_std` | 2.28 ✅ |
| `volume_agg_min` | 2.28 ✅ |
| `multi_timeframe_agg_min` | 2.01 ✅ |
| `macd_extended_agg_range` | 1.69 ✅ |
| `regime_agg_min` | 1.66 ✅ |
| `time_agg_min` | 1.28 ✅ |
| `time_pca_pc2` | 1.27 ✅ |

## Decision

**MODEL_LAB** — final=27, top_perm=0.01645, top_mi=0.1695, max_vif=7.44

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

![joint_swing_position_pca_pc2](plots/joint_swing_position_pca_pc2.png)

![joint_time_pca_pc2](plots/joint_time_pca_pc2.png)
