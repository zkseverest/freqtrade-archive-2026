# Feature Lab: mp_20260523_115604_QTUM_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `QTUM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **62**
- After MI top-N: **62**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_pca_pc1` | 0.01872 | 0.0547 |
| 2 | `microstructure_pca_pc2` | 0.01364 | 0.0077 |
| 3 | `multi_timeframe_pca_pc2` | 0.01028 | 0.0918 |
| 4 | `ichimoku_pca_pc2` | 0.00943 | 0.0000 |
| 5 | `regime_agg_range` | 0.00769 | 0.0100 |
| 6 | `multi_timeframe_agg_min` | 0.00626 | 0.0270 |
| 7 | `microstructure_agg_range` | 0.00605 | 0.0000 |
| 8 | `momentum_agg_range` | 0.00582 | 0.0291 |
| 9 | `multi_timeframe_pca_pc1` | 0.00453 | 0.0523 |
| 10 | `macd_extended_pca_pc2` | 0.00302 | 0.0000 |
| 11 | `microstructure_pca_pc1` | 0.00257 | 0.0155 |
| 12 | `returns_pca_pc2` | 0.00205 | 0.0000 |
| 13 | `swing_position_pca_pc2` | 0.00174 | 0.0472 |
| 14 | `multi_timeframe_agg_mean` | 0.00129 | 0.0853 |
| 15 | `regime_agg_mean` | 0.00124 | 0.0246 |
| 16 | `returns_agg_max` | 0.00078 | 0.0000 |
| 17 | `sequence_patterns_agg_min` | 0.00053 | 0.0000 |
| 18 | `ichimoku_pca_pc1` | 0.00005 | 0.0341 |
| 19 | `volume_agg_max` | 0.00000 | 0.0119 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_pca_pc1` | 8.20 ⚠️ |
| `regime_agg_range` | 6.97 ⚠️ |
| `microstructure_pca_pc1` | 5.72 ⚠️ |
| `regime_agg_mean` | 5.62 ⚠️ |
| `multi_timeframe_pca_pc1` | 5.22 ⚠️ |
| `macd_extended_pca_pc2` | 5.19 ⚠️ |
| `returns_agg_max` | 4.23 ✅ |
| `microstructure_pca_pc2` | 4.22 ✅ |
| `swing_position_pca_pc2` | 3.95 ✅ |
| `multi_timeframe_agg_mean` | 3.53 ✅ |
| `multi_timeframe_agg_min` | 3.28 ✅ |
| `multi_timeframe_pca_pc2` | 3.21 ✅ |
| `momentum_agg_range` | 2.53 ✅ |
| `microstructure_agg_range` | 2.22 ✅ |
| `ichimoku_pca_pc2` | 2.19 ✅ |
| `returns_pca_pc2` | 2.02 ✅ |
| `sequence_patterns_agg_min` | 1.70 ✅ |
| `volume_agg_max` | 1.24 ✅ |
| `time_pca_pc1` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.01872, top_mi=0.0918, max_vif=8.20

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

![joint_microstructure_pca_pc2](plots/joint_microstructure_pca_pc2.png)

![joint_multi_timeframe_pca_pc2](plots/joint_multi_timeframe_pca_pc2.png)

![joint_time_pca_pc1](plots/joint_time_pca_pc1.png)
