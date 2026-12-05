# Feature Lab: mp_20260523_115604_LTC_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **60**
- After MI top-N: **60**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns_agg_std` | 0.04618 | 0.0644 |
| 2 | `sequence_patterns_pca_pc1` | 0.01040 | 0.0394 |
| 3 | `swing_position_agg_range` | 0.01038 | 0.0437 |
| 4 | `momentum_agg_range` | 0.01036 | 0.0538 |
| 5 | `multi_timeframe_agg_mean` | 0.00926 | 0.0035 |
| 6 | `volume_pca_pc2` | 0.00515 | 0.0028 |
| 7 | `swing_position_agg_min` | 0.00508 | 0.0000 |
| 8 | `swing_position_agg_mean` | 0.00504 | 0.0000 |
| 9 | `returns_agg_min` | 0.00472 | 0.0043 |
| 10 | `volatility_agg_min` | 0.00304 | 0.0709 |
| 11 | `trend_pca_pc1` | 0.00277 | 0.0381 |
| 12 | `multi_timeframe_pca_pc2` | 0.00146 | 0.0000 |
| 13 | `ichimoku_pca_pc2` | 0.00121 | 0.0020 |
| 14 | `sequence_patterns_agg_min` | 0.00063 | 0.0874 |
| 15 | `volatility_agg_range` | 0.00058 | 0.0000 |
| 16 | `volume_agg_min` | 0.00043 | 0.0193 |
| 17 | `volatility_pca_pc2` | 0.00041 | 0.0564 |
| 18 | `swing_position_pca_pc2` | 0.00024 | 0.0000 |
| 19 | `multi_timeframe_agg_min` | 0.00017 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility_pca_pc2` | 9.48 ⚠️ |
| `returns_agg_min` | 8.02 ⚠️ |
| `trend_pca_pc1` | 6.60 ⚠️ |
| `sequence_patterns_pca_pc1` | 6.55 ⚠️ |
| `sequence_patterns_agg_min` | 4.92 ✅ |
| `swing_position_agg_mean` | 4.89 ✅ |
| `swing_position_agg_range` | 4.86 ✅ |
| `volatility_agg_range` | 4.78 ✅ |
| `volume_pca_pc2` | 4.24 ✅ |
| `multi_timeframe_agg_mean` | 3.39 ✅ |
| `multi_timeframe_pca_pc2` | 3.36 ✅ |
| `swing_position_agg_min` | 3.08 ✅ |
| `swing_position_pca_pc2` | 2.90 ✅ |
| `multi_timeframe_agg_min` | 2.28 ✅ |
| `volatility_agg_min` | 2.13 ✅ |
| `ichimoku_pca_pc2` | 2.00 ✅ |
| `momentum_agg_range` | 1.75 ✅ |
| `sequence_patterns_agg_std` | 1.56 ✅ |
| `volume_agg_min` | 1.54 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.04618, top_mi=0.0874, max_vif=9.48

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

![joint_sequence_patterns_agg_std](plots/joint_sequence_patterns_agg_std.png)

![joint_sequence_patterns_pca_pc1](plots/joint_sequence_patterns_pca_pc1.png)

![joint_swing_position_agg_range](plots/joint_swing_position_agg_range.png)
