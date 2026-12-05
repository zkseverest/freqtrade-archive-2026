# Feature Lab: mp_20260523_115604_LINK_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LINK/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_pca_pc1` | 0.02612 | 0.0061 |
| 2 | `volume_agg_max` | 0.01708 | 0.0000 |
| 3 | `sequence_patterns_pca_pc1` | 0.01646 | 0.0000 |
| 4 | `multi_timeframe_agg_mean` | 0.01413 | 0.0170 |
| 5 | `returns_agg_max` | 0.01188 | 0.0352 |
| 6 | `time_agg_min` | 0.01063 | 0.0000 |
| 7 | `trend_agg_min` | 0.00884 | 0.0000 |
| 8 | `regime_agg_std` | 0.00779 | 0.0000 |
| 9 | `returns_pca_pc1` | 0.00758 | 0.0000 |
| 10 | `multi_timeframe_pca_pc2` | 0.00678 | 0.0175 |
| 11 | `swing_position_pca_pc2` | 0.00599 | 0.0245 |
| 12 | `swing_position_agg_std` | 0.00559 | 0.0000 |
| 13 | `volatility_agg_min` | 0.00416 | 0.0549 |
| 14 | `regime_pca_pc1` | 0.00410 | 0.0529 |
| 15 | `time_pca_pc1` | 0.00404 | 0.0000 |
| 16 | `macd_extended_agg_min` | 0.00379 | 0.0000 |
| 17 | `sequence_patterns_agg_std` | 0.00359 | 0.0000 |
| 18 | `regime_agg_min` | 0.00352 | 0.0202 |
| 19 | `sequence_patterns_pca_pc2` | 0.00330 | 0.0000 |
| 20 | `sequence_patterns_agg_mean` | 0.00286 | 0.0309 |
| 21 | `macd_extended_pca_pc2` | 0.00215 | 0.0305 |
| 22 | `volatility_agg_range` | 0.00160 | 0.0769 |
| 23 | `time_pca_pc2` | 0.00107 | 0.0115 |
| 24 | `macd_extended_agg_range` | 0.00099 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `sequence_patterns_pca_pc1` | 8.11 ⚠️ |
| `returns_pca_pc1` | 7.03 ⚠️ |
| `returns_agg_max` | 6.58 ⚠️ |
| `macd_extended_pca_pc2` | 5.61 ⚠️ |
| `sequence_patterns_agg_mean` | 4.83 ✅ |
| `regime_pca_pc1` | 4.61 ✅ |
| `regime_agg_std` | 4.37 ✅ |
| `macd_extended_agg_min` | 4.36 ✅ |
| `multi_timeframe_agg_mean` | 3.69 ✅ |
| `volatility_agg_range` | 3.44 ✅ |
| `volume_agg_max` | 3.42 ✅ |
| `multi_timeframe_pca_pc2` | 2.68 ✅ |
| `sequence_patterns_pca_pc2` | 2.64 ✅ |
| `swing_position_pca_pc2` | 2.57 ✅ |
| `trend_agg_min` | 2.32 ✅ |
| `macd_extended_agg_range` | 2.00 ✅ |
| `swing_position_agg_std` | 1.82 ✅ |
| `volume_pca_pc1` | 1.80 ✅ |
| `sequence_patterns_agg_std` | 1.71 ✅ |
| `volatility_agg_min` | 1.53 ✅ |
| `regime_agg_min` | 1.49 ✅ |
| `time_pca_pc2` | 1.41 ✅ |
| `time_pca_pc1` | 1.39 ✅ |
| `time_agg_min` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02612, top_mi=0.0769, max_vif=8.11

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

![joint_sequence_patterns_pca_pc1](plots/joint_sequence_patterns_pca_pc1.png)

![joint_volume_agg_max](plots/joint_volume_agg_max.png)

![joint_volume_pca_pc1](plots/joint_volume_pca_pc1.png)
