# Feature Lab: mp_20260523_115604_ETH_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ETH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **68**
- After MI top-N: **68**
- After permutation importance: **26**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position_pca_pc2` | 0.02810 | 0.0000 |
| 2 | `sequence_patterns_agg_mean` | 0.02367 | 0.0000 |
| 3 | `multi_timeframe_pca_pc2` | 0.01771 | 0.0090 |
| 4 | `returns_agg_min` | 0.01731 | 0.0214 |
| 5 | `time_agg_range` | 0.01516 | 0.1137 |
| 6 | `momentum_agg_min` | 0.01408 | 0.0000 |
| 7 | `regime_pca_pc1` | 0.01019 | 0.0000 |
| 8 | `volume_pca_pc1` | 0.01013 | 0.0286 |
| 9 | `macd_extended_pca_pc1` | 0.00886 | 0.0000 |
| 10 | `ichimoku_agg_range` | 0.00824 | 0.0073 |
| 11 | `regime_agg_max` | 0.00776 | 0.0000 |
| 12 | `swing_position_agg_min` | 0.00745 | 0.0000 |
| 13 | `sequence_patterns_pca_pc1` | 0.00709 | 0.0000 |
| 14 | `volume_agg_min` | 0.00688 | 0.0340 |
| 15 | `microstructure_agg_min` | 0.00628 | 0.0467 |
| 16 | `momentum_agg_max` | 0.00530 | 0.0326 |
| 17 | `volatility_pca_pc1` | 0.00499 | 0.0511 |
| 18 | `sequence_patterns_agg_std` | 0.00473 | 0.0000 |
| 19 | `regime_pca_pc2` | 0.00461 | 0.0064 |
| 20 | `swing_position_agg_mean` | 0.00408 | 0.0000 |
| 21 | `time_pca_pc1` | 0.00326 | 0.1123 |
| 22 | `multi_timeframe_agg_min` | 0.00307 | 0.0000 |
| 23 | `multi_timeframe_agg_range` | 0.00306 | 0.0037 |
| 24 | `volatility_agg_min` | 0.00195 | 0.0000 |
| 25 | `trend_pca_pc2` | 0.00141 | 0.0000 |
| 26 | `macd_extended_agg_min` | 0.00133 | 0.0196 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_pca_pc1` | 8.18 ⚠️ |
| `multi_timeframe_agg_range` | 8.16 ⚠️ |
| `returns_agg_min` | 7.75 ⚠️ |
| `regime_pca_pc2` | 6.36 ⚠️ |
| `trend_pca_pc2` | 6.14 ⚠️ |
| `sequence_patterns_pca_pc1` | 6.05 ⚠️ |
| `swing_position_pca_pc2` | 5.91 ⚠️ |
| `multi_timeframe_pca_pc2` | 4.87 ✅ |
| `regime_agg_max` | 4.80 ✅ |
| `sequence_patterns_agg_mean` | 4.60 ✅ |
| `volatility_pca_pc1` | 4.23 ✅ |
| `swing_position_agg_min` | 4.17 ✅ |
| `macd_extended_agg_min` | 3.90 ✅ |
| `macd_extended_pca_pc1` | 3.35 ✅ |
| `swing_position_agg_mean` | 2.94 ✅ |
| `ichimoku_agg_range` | 2.90 ✅ |
| `momentum_agg_min` | 2.77 ✅ |
| `microstructure_agg_min` | 2.72 ✅ |
| `multi_timeframe_agg_min` | 2.52 ✅ |
| `volume_pca_pc1` | 1.95 ✅ |
| `time_pca_pc1` | 1.81 ✅ |
| `time_agg_range` | 1.59 ✅ |
| `volume_agg_min` | 1.59 ✅ |
| `sequence_patterns_agg_std` | 1.43 ✅ |
| `volatility_agg_min` | 1.43 ✅ |
| `momentum_agg_max` | 1.43 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.02810, top_mi=0.1137, max_vif=8.18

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

![joint_multi_timeframe_pca_pc2](plots/joint_multi_timeframe_pca_pc2.png)

![joint_sequence_patterns_agg_mean](plots/joint_sequence_patterns_agg_mean.png)

![joint_swing_position_pca_pc2](plots/joint_swing_position_pca_pc2.png)
