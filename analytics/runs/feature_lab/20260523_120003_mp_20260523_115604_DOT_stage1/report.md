# Feature Lab: mp_20260523_115604_DOT_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOT/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_agg_min` | 0.01338 | 0.0403 |
| 2 | `volume_agg_min` | 0.00999 | 0.0791 |
| 3 | `regime_pca_pc2` | 0.00893 | 0.0156 |
| 4 | `multi_timeframe_agg_mean` | 0.00792 | 0.0336 |
| 5 | `swing_position_agg_range` | 0.00726 | 0.0120 |
| 6 | `returns_agg_min` | 0.00536 | 0.0048 |
| 7 | `volume_pca_pc2` | 0.00510 | 0.0109 |
| 8 | `sequence_patterns_pca_pc2` | 0.00324 | 0.0012 |
| 9 | `swing_position_agg_mean` | 0.00321 | 0.0176 |
| 10 | `multi_timeframe_agg_max` | 0.00271 | 0.4187 |
| 11 | `macd_extended_pca_pc2` | 0.00268 | 0.0000 |
| 12 | `multi_timeframe_pca_pc2` | 0.00243 | 0.0168 |
| 13 | `macd_extended_pca_pc1` | 0.00145 | 0.0051 |
| 14 | `macd_extended_agg_range` | 0.00119 | 0.0000 |
| 15 | `volatility_agg_range` | 0.00101 | 0.0022 |
| 16 | `time_agg_range` | 0.00032 | 0.0197 |
| 17 | `trend_pca_pc2` | 0.00028 | 0.0169 |
| 18 | `volume_agg_max` | 0.00009 | 0.0112 |
| 19 | `multi_timeframe_agg_min` | 0.00000 | 0.1371 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_max` | 8.87 ⚠️ |
| `volume_pca_pc2` | 6.51 ⚠️ |
| `multi_timeframe_agg_mean` | 5.39 ⚠️ |
| `volume_agg_max` | 4.53 ✅ |
| `swing_position_agg_range` | 4.39 ✅ |
| `macd_extended_pca_pc2` | 4.04 ✅ |
| `swing_position_agg_mean` | 3.93 ✅ |
| `returns_agg_min` | 3.37 ✅ |
| `multi_timeframe_pca_pc2` | 3.06 ✅ |
| `regime_pca_pc2` | 3.04 ✅ |
| `volatility_agg_range` | 2.37 ✅ |
| `multi_timeframe_agg_min` | 2.19 ✅ |
| `trend_pca_pc2` | 2.11 ✅ |
| `macd_extended_pca_pc1` | 1.73 ✅ |
| `regime_agg_min` | 1.67 ✅ |
| `macd_extended_agg_range` | 1.54 ✅ |
| `sequence_patterns_pca_pc2` | 1.52 ✅ |
| `volume_agg_min` | 1.39 ✅ |
| `time_agg_range` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.01338, top_mi=0.4187, max_vif=8.87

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

![joint_regime_agg_min](plots/joint_regime_agg_min.png)

![joint_regime_pca_pc2](plots/joint_regime_pca_pc2.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
