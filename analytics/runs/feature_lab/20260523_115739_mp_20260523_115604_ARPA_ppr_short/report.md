# Feature Lab: mp_20260523_115604_ARPA_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ARPA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_agg_min` | 0.01659 | 0.0134 |
| 2 | `regime_agg_mean` | 0.01361 | 0.0000 |
| 3 | `momentum_agg_min` | 0.01035 | 0.0564 |
| 4 | `macd_extended_pca_pc1` | 0.00988 | 0.0000 |
| 5 | `trend_agg_min` | 0.00636 | 0.0297 |
| 6 | `sequence_patterns_agg_range` | 0.00600 | 0.0109 |
| 7 | `sequence_patterns_agg_mean` | 0.00505 | 0.0000 |
| 8 | `sequence_patterns_agg_std` | 0.00434 | 0.0603 |
| 9 | `momentum_pca_pc1` | 0.00344 | 0.0000 |
| 10 | `sequence_patterns_pca_pc1` | 0.00341 | 0.0077 |
| 11 | `swing_position_pca_pc2` | 0.00250 | 0.0000 |
| 12 | `multi_timeframe_agg_std` | 0.00236 | 0.0014 |
| 13 | `time_pca_pc2` | 0.00227 | 0.0289 |
| 14 | `microstructure_pca_pc2` | 0.00186 | 0.0000 |
| 15 | `trend_pca_pc1` | 0.00150 | 0.0000 |
| 16 | `volume_agg_max` | 0.00143 | 0.0939 |
| 17 | `returns_pca_pc2` | 0.00125 | 0.0178 |
| 18 | `returns_agg_range` | 0.00122 | 0.0000 |
| 19 | `microstructure_agg_max` | 0.00083 | 0.0000 |
| 20 | `multi_timeframe_pca_pc2` | 0.00058 | 0.0418 |
| 21 | `swing_position_agg_range` | 0.00053 | 0.0000 |
| 22 | `macd_extended_agg_range` | 0.00018 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend_pca_pc1` | 7.81 ⚠️ |
| `momentum_pca_pc1` | 6.14 ⚠️ |
| `sequence_patterns_agg_std` | 5.80 ⚠️ |
| `sequence_patterns_agg_range` | 4.52 ✅ |
| `multi_timeframe_agg_std` | 4.36 ✅ |
| `microstructure_pca_pc2` | 3.95 ✅ |
| `sequence_patterns_pca_pc1` | 3.57 ✅ |
| `swing_position_pca_pc2` | 3.35 ✅ |
| `momentum_agg_min` | 2.74 ✅ |
| `trend_agg_min` | 2.70 ✅ |
| `multi_timeframe_pca_pc2` | 2.52 ✅ |
| `sequence_patterns_agg_mean` | 2.32 ✅ |
| `regime_agg_mean` | 2.20 ✅ |
| `macd_extended_pca_pc1` | 2.18 ✅ |
| `microstructure_agg_max` | 1.93 ✅ |
| `returns_agg_range` | 1.92 ✅ |
| `returns_pca_pc2` | 1.55 ✅ |
| `swing_position_agg_range` | 1.49 ✅ |
| `macd_extended_agg_range` | 1.45 ✅ |
| `time_pca_pc2` | 1.26 ✅ |
| `regime_agg_min` | 1.22 ✅ |
| `volume_agg_max` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.01659, top_mi=0.0939, max_vif=7.81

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

![joint_momentum_agg_min](plots/joint_momentum_agg_min.png)

![joint_regime_agg_mean](plots/joint_regime_agg_mean.png)

![joint_regime_agg_min](plots/joint_regime_agg_min.png)
