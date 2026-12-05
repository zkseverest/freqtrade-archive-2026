# Feature Lab: mp_20260523_115604_LTC_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **16**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_agg_min` | 0.01484 | 0.0000 |
| 2 | `momentum_agg_range` | 0.01260 | 0.0000 |
| 3 | `sequence_patterns_agg_range` | 0.00998 | 0.0565 |
| 4 | `regime_pca_pc1` | 0.00804 | 0.0000 |
| 5 | `sequence_patterns_pca_pc1` | 0.00601 | 0.0000 |
| 6 | `swing_position_agg_mean` | 0.00576 | 0.0086 |
| 7 | `returns_agg_max` | 0.00492 | 0.0448 |
| 8 | `volume_agg_max` | 0.00398 | 0.0118 |
| 9 | `swing_position_pca_pc2` | 0.00302 | 0.0000 |
| 10 | `returns_agg_min` | 0.00217 | 0.0180 |
| 11 | `multi_timeframe_pca_pc1` | 0.00130 | 0.0000 |
| 12 | `macd_extended_agg_min` | 0.00126 | 0.0153 |
| 13 | `regime_agg_mean` | 0.00109 | 0.0000 |
| 14 | `macd_extended_pca_pc2` | 0.00087 | 0.0281 |
| 15 | `multi_timeframe_pca_pc2` | 0.00075 | 0.0000 |
| 16 | `multi_timeframe_agg_min` | 0.00041 | 0.0132 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_pca_pc1` | 4.58 ✅ |
| `returns_agg_min` | 4.41 ✅ |
| `macd_extended_agg_min` | 4.41 ✅ |
| `macd_extended_pca_pc2` | 3.71 ✅ |
| `regime_agg_mean` | 3.61 ✅ |
| `regime_pca_pc1` | 3.46 ✅ |
| `swing_position_pca_pc2` | 3.10 ✅ |
| `multi_timeframe_agg_min` | 2.81 ✅ |
| `returns_agg_max` | 2.76 ✅ |
| `momentum_agg_range` | 2.70 ✅ |
| `multi_timeframe_pca_pc2` | 2.33 ✅ |
| `sequence_patterns_pca_pc1` | 2.06 ✅ |
| `swing_position_agg_mean` | 1.64 ✅ |
| `sequence_patterns_agg_range` | 1.40 ✅ |
| `volume_agg_max` | 1.12 ✅ |
| `time_agg_min` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=16, top_perm=0.01484, top_mi=0.0565, max_vif=4.58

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

![joint_momentum_agg_range](plots/joint_momentum_agg_range.png)

![joint_sequence_patterns_agg_range](plots/joint_sequence_patterns_agg_range.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
