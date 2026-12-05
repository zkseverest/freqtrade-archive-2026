# Feature Lab: mp_20260523_115604_BTC_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **69**
- After MI top-N: **69**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku_pca_pc2` | 0.00921 | 0.0194 |
| 2 | `macd_extended_agg_max` | 0.00907 | 0.0309 |
| 3 | `macd_extended_agg_mean` | 0.00723 | 0.0000 |
| 4 | `volume_pca_pc1` | 0.00704 | 0.0706 |
| 5 | `returns_pca_pc2` | 0.00589 | 0.0170 |
| 6 | `swing_position_agg_min` | 0.00491 | 0.0156 |
| 7 | `microstructure_agg_range` | 0.00403 | 0.0000 |
| 8 | `macd_extended_pca_pc1` | 0.00383 | 0.0570 |
| 9 | `regime_agg_max` | 0.00340 | 0.0595 |
| 10 | `volume_agg_max` | 0.00319 | 0.0000 |
| 11 | `multi_timeframe_agg_min` | 0.00318 | 0.0317 |
| 12 | `multi_timeframe_agg_max` | 0.00315 | 0.0659 |
| 13 | `sequence_patterns_agg_std` | 0.00215 | 0.0153 |
| 14 | `volatility_pca_pc2` | 0.00172 | 0.0000 |
| 15 | `returns_agg_std` | 0.00155 | 0.0000 |
| 16 | `volume_agg_mean` | 0.00125 | 0.0000 |
| 17 | `sequence_patterns_agg_range` | 0.00121 | 0.0034 |
| 18 | `returns_agg_range` | 0.00112 | 0.0000 |
| 19 | `microstructure_agg_min` | 0.00101 | 0.0000 |
| 20 | `ichimoku_agg_min` | 0.00087 | 0.0000 |
| 21 | `momentum_agg_min` | 0.00047 | 0.0105 |
| 22 | `sequence_patterns_agg_mean` | 0.00007 | 0.0284 |
| 23 | `multi_timeframe_agg_mean` | 0.00002 | 0.0000 |
| 24 | `trend_agg_max` | 0.00000 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_std` | 9.87 ⚠️ |
| `multi_timeframe_agg_max` | 9.81 ⚠️ |
| `returns_agg_range` | 7.59 ⚠️ |
| `volume_agg_mean` | 6.86 ⚠️ |
| `trend_agg_max` | 6.10 ⚠️ |
| `volume_agg_max` | 6.02 ⚠️ |
| `volatility_pca_pc2` | 4.97 ✅ |
| `macd_extended_agg_mean` | 4.84 ✅ |
| `microstructure_agg_min` | 4.82 ✅ |
| `macd_extended_agg_max` | 4.49 ✅ |
| `microstructure_agg_range` | 4.47 ✅ |
| `macd_extended_pca_pc1` | 4.04 ✅ |
| `sequence_patterns_agg_std` | 3.69 ✅ |
| `sequence_patterns_agg_range` | 3.48 ✅ |
| `ichimoku_agg_min` | 3.31 ✅ |
| `volume_pca_pc1` | 3.29 ✅ |
| `swing_position_agg_min` | 3.02 ✅ |
| `multi_timeframe_agg_mean` | 2.59 ✅ |
| `regime_agg_max` | 2.21 ✅ |
| `ichimoku_pca_pc2` | 2.09 ✅ |
| `returns_pca_pc2` | 1.99 ✅ |
| `multi_timeframe_agg_min` | 1.96 ✅ |
| `sequence_patterns_agg_mean` | 1.45 ✅ |
| `momentum_agg_min` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.00921, top_mi=0.0706, max_vif=9.87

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

![joint_ichimoku_pca_pc2](plots/joint_ichimoku_pca_pc2.png)

![joint_macd_extended_agg_max](plots/joint_macd_extended_agg_max.png)

![joint_macd_extended_agg_mean](plots/joint_macd_extended_agg_mean.png)
