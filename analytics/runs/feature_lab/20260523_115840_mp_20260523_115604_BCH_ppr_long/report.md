# Feature Lab: mp_20260523_115604_BCH_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **68**
- After MI top-N: **68**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_pca_pc1` | 0.02340 | 0.0374 |
| 2 | `trend_agg_range` | 0.01475 | 0.0142 |
| 3 | `sequence_patterns_pca_pc2` | 0.01387 | 0.0351 |
| 4 | `returns_agg_range` | 0.01188 | 0.0001 |
| 5 | `macd_extended_agg_range` | 0.00870 | 0.0061 |
| 6 | `volatility_agg_range` | 0.00655 | 0.0302 |
| 7 | `multi_timeframe_agg_std` | 0.00482 | 0.0000 |
| 8 | `macd_extended_pca_pc1` | 0.00453 | 0.0000 |
| 9 | `time_agg_min` | 0.00369 | 0.0000 |
| 10 | `regime_agg_min` | 0.00324 | 0.1231 |
| 11 | `macd_extended_agg_min` | 0.00289 | 0.0000 |
| 12 | `time_pca_pc1` | 0.00278 | 0.0000 |
| 13 | `multi_timeframe_pca_pc1` | 0.00257 | 0.0086 |
| 14 | `volume_pca_pc2` | 0.00154 | 0.0000 |
| 15 | `macd_extended_pca_pc2` | 0.00153 | 0.1151 |
| 16 | `microstructure_agg_range` | 0.00144 | 0.0446 |
| 17 | `volume_agg_min` | 0.00131 | 0.0000 |
| 18 | `swing_position_agg_mean` | 0.00070 | 0.0500 |
| 19 | `returns_agg_mean` | 0.00046 | 0.0000 |
| 20 | `multi_timeframe_pca_pc2` | 0.00017 | 0.0233 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_mean` | 8.42 ⚠️ |
| `macd_extended_pca_pc2` | 7.95 ⚠️ |
| `macd_extended_agg_min` | 6.75 ⚠️ |
| `multi_timeframe_agg_std` | 4.72 ✅ |
| `volume_pca_pc2` | 3.61 ✅ |
| `volatility_agg_range` | 3.18 ✅ |
| `returns_agg_range` | 2.59 ✅ |
| `multi_timeframe_pca_pc1` | 2.59 ✅ |
| `multi_timeframe_pca_pc2` | 2.54 ✅ |
| `trend_agg_range` | 2.46 ✅ |
| `swing_position_agg_mean` | 1.86 ✅ |
| `volume_pca_pc1` | 1.76 ✅ |
| `macd_extended_agg_range` | 1.68 ✅ |
| `microstructure_agg_range` | 1.58 ✅ |
| `macd_extended_pca_pc1` | 1.39 ✅ |
| `regime_agg_min` | 1.34 ✅ |
| `sequence_patterns_pca_pc2` | 1.32 ✅ |
| `volume_agg_min` | 1.30 ✅ |
| `time_agg_min` | 1.22 ✅ |
| `time_pca_pc1` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02340, top_mi=0.1231, max_vif=8.42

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

![joint_sequence_patterns_pca_pc2](plots/joint_sequence_patterns_pca_pc2.png)

![joint_trend_agg_range](plots/joint_trend_agg_range.png)

![joint_volume_pca_pc1](plots/joint_volume_pca_pc1.png)
