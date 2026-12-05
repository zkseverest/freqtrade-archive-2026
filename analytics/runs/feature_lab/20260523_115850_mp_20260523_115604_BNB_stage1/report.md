# Feature Lab: mp_20260523_115604_BNB_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BNB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended_pca_pc1` | 0.00708 | 0.0000 |
| 2 | `sequence_patterns_agg_range` | 0.00598 | 0.0104 |
| 3 | `multi_timeframe_pca_pc2` | 0.00287 | 0.0312 |
| 4 | `returns_agg_range` | 0.00284 | 0.0014 |
| 5 | `ichimoku_agg_max` | 0.00226 | 0.0015 |
| 6 | `volume_pca_pc2` | 0.00215 | 0.0088 |
| 7 | `swing_position_pca_pc2` | 0.00105 | 0.0034 |
| 8 | `momentum_agg_range` | 0.00092 | 0.0069 |
| 9 | `returns_pca_pc1` | 0.00065 | 0.0000 |
| 10 | `volume_pca_pc1` | 0.00053 | 0.0000 |
| 11 | `ichimoku_agg_range` | 0.00039 | 0.0000 |
| 12 | `trend_agg_min` | 0.00038 | 0.0000 |
| 13 | `momentum_agg_max` | 0.00029 | 0.0000 |
| 14 | `time_agg_range` | 0.00024 | 0.0165 |
| 15 | `macd_extended_agg_min` | 0.00012 | 0.0016 |
| 16 | `microstructure_pca_pc2` | 0.00011 | 0.0000 |
| 17 | `trend_agg_mean` | 0.00005 | 0.0162 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_agg_max` | 7.00 ⚠️ |
| `returns_pca_pc1` | 4.75 ✅ |
| `volume_pca_pc2` | 4.32 ✅ |
| `macd_extended_agg_min` | 3.45 ✅ |
| `trend_agg_min` | 3.39 ✅ |
| `ichimoku_agg_range` | 3.35 ✅ |
| `momentum_agg_max` | 3.15 ✅ |
| `swing_position_pca_pc2` | 2.76 ✅ |
| `trend_agg_mean` | 2.51 ✅ |
| `multi_timeframe_pca_pc2` | 2.35 ✅ |
| `macd_extended_pca_pc1` | 2.18 ✅ |
| `momentum_agg_range` | 1.83 ✅ |
| `microstructure_pca_pc2` | 1.81 ✅ |
| `returns_agg_range` | 1.72 ✅ |
| `volume_pca_pc1` | 1.33 ✅ |
| `sequence_patterns_agg_range` | 1.20 ✅ |
| `time_agg_range` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.00708, top_mi=0.0312, max_vif=7.00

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

![joint_macd_extended_pca_pc1](plots/joint_macd_extended_pca_pc1.png)

![joint_multi_timeframe_pca_pc2](plots/joint_multi_timeframe_pca_pc2.png)

![joint_sequence_patterns_agg_range](plots/joint_sequence_patterns_agg_range.png)
