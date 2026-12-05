# Feature Lab: mp_20260523_115604_ADA_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ADA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility_agg_range` | 0.02277 | 0.0158 |
| 2 | `returns_pca_pc1` | 0.01791 | 0.0405 |
| 3 | `returns_pca_pc2` | 0.01687 | 0.0000 |
| 4 | `macd_extended_pca_pc1` | 0.01423 | 0.0200 |
| 5 | `sequence_patterns_agg_std` | 0.01352 | 0.0624 |
| 6 | `volume_pca_pc1` | 0.00923 | 0.0000 |
| 7 | `multi_timeframe_agg_mean` | 0.00884 | 0.0700 |
| 8 | `sequence_patterns_agg_mean` | 0.00500 | 0.0116 |
| 9 | `swing_position_agg_min` | 0.00475 | 0.0125 |
| 10 | `ichimoku_pca_pc1` | 0.00468 | 0.0000 |
| 11 | `time_agg_min` | 0.00468 | 0.0511 |
| 12 | `time_agg_range` | 0.00431 | 0.0236 |
| 13 | `swing_position_agg_mean` | 0.00329 | 0.0415 |
| 14 | `momentum_agg_min` | 0.00261 | 0.0013 |
| 15 | `swing_position_agg_range` | 0.00246 | 0.0672 |
| 16 | `multi_timeframe_agg_min` | 0.00181 | 0.0624 |
| 17 | `ichimoku_agg_max` | 0.00145 | 0.0000 |
| 18 | `trend_agg_range` | 0.00135 | 0.0585 |
| 19 | `ichimoku_pca_pc2` | 0.00076 | 0.0199 |
| 20 | `macd_extended_agg_min` | 0.00066 | 0.0000 |
| 21 | `microstructure_pca_pc1` | 0.00058 | 0.0102 |
| 22 | `volume_pca_pc2` | 0.00029 | 0.0000 |
| 23 | `macd_extended_agg_range` | 0.00022 | 0.0144 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_pca_pc1` | 8.90 ⚠️ |
| `returns_pca_pc1` | 5.33 ⚠️ |
| `volume_pca_pc2` | 4.83 ✅ |
| `macd_extended_agg_min` | 4.66 ✅ |
| `swing_position_agg_min` | 4.38 ✅ |
| `swing_position_agg_mean` | 4.31 ✅ |
| `ichimoku_agg_max` | 4.30 ✅ |
| `microstructure_pca_pc1` | 3.94 ✅ |
| `swing_position_agg_range` | 3.76 ✅ |
| `volatility_agg_range` | 2.29 ✅ |
| `trend_agg_range` | 1.99 ✅ |
| `sequence_patterns_agg_mean` | 1.95 ✅ |
| `returns_pca_pc2` | 1.80 ✅ |
| `macd_extended_agg_range` | 1.75 ✅ |
| `momentum_agg_min` | 1.74 ✅ |
| `ichimoku_pca_pc2` | 1.73 ✅ |
| `macd_extended_pca_pc1` | 1.73 ✅ |
| `multi_timeframe_agg_min` | 1.60 ✅ |
| `multi_timeframe_agg_mean` | 1.43 ✅ |
| `time_agg_min` | 1.28 ✅ |
| `sequence_patterns_agg_std` | 1.27 ✅ |
| `volume_pca_pc1` | 1.25 ✅ |
| `time_agg_range` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.02277, top_mi=0.0700, max_vif=8.90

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

![joint_returns_pca_pc1](plots/joint_returns_pca_pc1.png)

![joint_returns_pca_pc2](plots/joint_returns_pca_pc2.png)

![joint_volatility_agg_range](plots/joint_volatility_agg_range.png)
