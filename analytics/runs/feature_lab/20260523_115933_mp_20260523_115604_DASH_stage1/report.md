# Feature Lab: mp_20260523_115604_DASH_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DASH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **67**
- After MI top-N: **67**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum_agg_max` | 0.00870 | 0.0124 |
| 2 | `volatility_agg_max` | 0.00548 | 0.0073 |
| 3 | `trend_agg_min` | 0.00466 | 0.0019 |
| 4 | `multi_timeframe_agg_max` | 0.00236 | 0.3864 |
| 5 | `swing_position_agg_range` | 0.00232 | 0.0058 |
| 6 | `microstructure_pca_pc2` | 0.00232 | 0.0038 |
| 7 | `time_pca_pc1` | 0.00208 | 0.0000 |
| 8 | `returns_agg_std` | 0.00202 | 0.0000 |
| 9 | `volume_pca_pc1` | 0.00199 | 0.0000 |
| 10 | `multi_timeframe_pca_pc2` | 0.00177 | 0.1593 |
| 11 | `returns_pca_pc2` | 0.00149 | 0.0050 |
| 12 | `swing_position_agg_mean` | 0.00144 | 0.0053 |
| 13 | `returns_agg_range` | 0.00086 | 0.0083 |
| 14 | `sequence_patterns_pca_pc2` | 0.00074 | 0.0086 |
| 15 | `time_agg_min` | 0.00067 | 0.0022 |
| 16 | `regime_agg_mean` | 0.00065 | 0.0125 |
| 17 | `returns_agg_mean` | 0.00022 | 0.0099 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_std` | 6.96 ⚠️ |
| `returns_agg_range` | 6.34 ⚠️ |
| `returns_agg_mean` | 5.36 ⚠️ |
| `swing_position_agg_mean` | 3.26 ✅ |
| `momentum_agg_max` | 3.21 ✅ |
| `swing_position_agg_range` | 3.17 ✅ |
| `multi_timeframe_agg_max` | 3.16 ✅ |
| `trend_agg_min` | 2.30 ✅ |
| `volatility_agg_max` | 2.02 ✅ |
| `microstructure_pca_pc2` | 1.95 ✅ |
| `multi_timeframe_pca_pc2` | 1.79 ✅ |
| `regime_agg_mean` | 1.68 ✅ |
| `sequence_patterns_pca_pc2` | 1.63 ✅ |
| `volume_pca_pc1` | 1.59 ✅ |
| `returns_pca_pc2` | 1.30 ✅ |
| `time_pca_pc1` | 1.12 ✅ |
| `time_agg_min` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.00870, top_mi=0.3864, max_vif=6.96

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

![joint_momentum_agg_max](plots/joint_momentum_agg_max.png)

![joint_trend_agg_min](plots/joint_trend_agg_min.png)

![joint_volatility_agg_max](plots/joint_volatility_agg_max.png)
