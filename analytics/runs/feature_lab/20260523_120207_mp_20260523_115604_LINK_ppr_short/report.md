# Feature Lab: mp_20260523_115604_LINK_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `LINK/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **16**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku_pca_pc2` | 0.02382 | 0.0773 |
| 2 | `multi_timeframe_agg_mean` | 0.02016 | 0.0000 |
| 3 | `sequence_patterns_pca_pc2` | 0.00955 | 0.0000 |
| 4 | `sequence_patterns_agg_mean` | 0.00853 | 0.0080 |
| 5 | `macd_extended_pca_pc1` | 0.00641 | 0.0000 |
| 6 | `macd_extended_agg_min` | 0.00600 | 0.0000 |
| 7 | `multi_timeframe_agg_max` | 0.00520 | 0.0180 |
| 8 | `swing_position_agg_min` | 0.00502 | 0.0000 |
| 9 | `volume_pca_pc1` | 0.00471 | 0.0000 |
| 10 | `ichimoku_agg_range` | 0.00416 | 0.0000 |
| 11 | `returns_agg_range` | 0.00316 | 0.0481 |
| 12 | `sequence_patterns_pca_pc1` | 0.00306 | 0.0000 |
| 13 | `volume_agg_min` | 0.00218 | 0.0890 |
| 14 | `trend_agg_min` | 0.00192 | 0.0000 |
| 15 | `multi_timeframe_agg_min` | 0.00111 | 0.0000 |
| 16 | `trend_agg_max` | 0.00043 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_max` | 6.23 ⚠️ |
| `swing_position_agg_min` | 3.23 ✅ |
| `macd_extended_agg_min` | 3.09 ✅ |
| `sequence_patterns_pca_pc1` | 2.59 ✅ |
| `trend_agg_min` | 2.22 ✅ |
| `ichimoku_pca_pc2` | 2.07 ✅ |
| `multi_timeframe_agg_min` | 1.82 ✅ |
| `trend_agg_max` | 1.74 ✅ |
| `ichimoku_agg_range` | 1.62 ✅ |
| `multi_timeframe_agg_mean` | 1.60 ✅ |
| `returns_agg_range` | 1.59 ✅ |
| `sequence_patterns_pca_pc2` | 1.57 ✅ |
| `sequence_patterns_agg_mean` | 1.34 ✅ |
| `macd_extended_pca_pc1` | 1.32 ✅ |
| `volume_pca_pc1` | 1.26 ✅ |
| `volume_agg_min` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=16, top_perm=0.02382, top_mi=0.0890, max_vif=6.23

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

![joint_multi_timeframe_agg_mean](plots/joint_multi_timeframe_agg_mean.png)

![joint_sequence_patterns_pca_pc2](plots/joint_sequence_patterns_pca_pc2.png)
