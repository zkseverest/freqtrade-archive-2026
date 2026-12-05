# Feature Lab: mp_20260523_115604_AVAX_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AVAX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns_pca_pc2` | 0.01788 | 0.0233 |
| 2 | `multi_timeframe_agg_mean` | 0.01253 | 0.0653 |
| 3 | `volatility_agg_range` | 0.01068 | 0.0346 |
| 4 | `multi_timeframe_pca_pc2` | 0.01028 | 0.0213 |
| 5 | `time_agg_min` | 0.00902 | 0.0000 |
| 6 | `volume_agg_max` | 0.00865 | 0.0147 |
| 7 | `time_pca_pc2` | 0.00717 | 0.0093 |
| 8 | `swing_position_agg_mean` | 0.00589 | 0.0169 |
| 9 | `volatility_agg_min` | 0.00376 | 0.0000 |
| 10 | `sequence_patterns_agg_std` | 0.00284 | 0.0000 |
| 11 | `multi_timeframe_agg_min` | 0.00284 | 0.0192 |
| 12 | `returns_agg_range` | 0.00241 | 0.0215 |
| 13 | `volume_agg_min` | 0.00241 | 0.0426 |
| 14 | `momentum_pca_pc1` | 0.00191 | 0.0505 |
| 15 | `macd_extended_agg_range` | 0.00112 | 0.0000 |
| 16 | `ichimoku_pca_pc2` | 0.00096 | 0.0000 |
| 17 | `macd_extended_agg_min` | 0.00042 | 0.0000 |
| 18 | `returns_agg_std` | 0.00042 | 0.0000 |
| 19 | `swing_position_pca_pc2` | 0.00037 | 0.0377 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_std` | 7.31 ⚠️ |
| `returns_agg_range` | 6.29 ⚠️ |
| `momentum_pca_pc1` | 4.48 ✅ |
| `volume_agg_max` | 3.80 ✅ |
| `swing_position_pca_pc2` | 3.49 ✅ |
| `macd_extended_agg_min` | 3.47 ✅ |
| `multi_timeframe_pca_pc2` | 3.04 ✅ |
| `multi_timeframe_agg_mean` | 2.91 ✅ |
| `volatility_agg_range` | 2.65 ✅ |
| `ichimoku_pca_pc2` | 2.63 ✅ |
| `multi_timeframe_agg_min` | 2.25 ✅ |
| `volatility_agg_min` | 1.96 ✅ |
| `sequence_patterns_pca_pc2` | 1.70 ✅ |
| `volume_agg_min` | 1.64 ✅ |
| `swing_position_agg_mean` | 1.64 ✅ |
| `macd_extended_agg_range` | 1.63 ✅ |
| `sequence_patterns_agg_std` | 1.30 ✅ |
| `time_pca_pc2` | 1.18 ✅ |
| `time_agg_min` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.01788, top_mi=0.0653, max_vif=7.31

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

![joint_multi_timeframe_agg_mean](plots/joint_multi_timeframe_agg_mean.png)

![joint_sequence_patterns_pca_pc2](plots/joint_sequence_patterns_pca_pc2.png)

![joint_volatility_agg_range](plots/joint_volatility_agg_range.png)
