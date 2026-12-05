# Feature Lab: mp_20260523_115604_1INCH_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1INCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_agg_min` | 0.00975 | 0.0259 |
| 2 | `returns_agg_min` | 0.00873 | 0.0160 |
| 3 | `regime_agg_mean` | 0.00698 | 0.0011 |
| 4 | `swing_position_agg_range` | 0.00676 | 0.0096 |
| 5 | `multi_timeframe_pca_pc2` | 0.00632 | 0.0334 |
| 6 | `trend_pca_pc1` | 0.00623 | 0.0185 |
| 7 | `multi_timeframe_agg_min` | 0.00345 | 0.1152 |
| 8 | `microstructure_agg_max` | 0.00321 | 0.0127 |
| 9 | `sequence_patterns_pca_pc2` | 0.00248 | 0.0031 |
| 10 | `momentum_agg_max` | 0.00217 | 0.0081 |
| 11 | `time_agg_min` | 0.00206 | 0.0135 |
| 12 | `volume_pca_pc1` | 0.00200 | 0.0021 |
| 13 | `sequence_patterns_agg_std` | 0.00171 | 0.0154 |
| 14 | `time_agg_range` | 0.00166 | 0.0000 |
| 15 | `ichimoku_agg_range` | 0.00106 | 0.0064 |
| 16 | `trend_agg_range` | 0.00099 | 0.0049 |
| 17 | `trend_agg_min` | 0.00098 | 0.0005 |
| 18 | `returns_pca_pc1` | 0.00049 | 0.0000 |
| 19 | `microstructure_pca_pc2` | 0.00048 | 0.0004 |
| 20 | `returns_agg_std` | 0.00037 | 0.0069 |
| 21 | `swing_position_agg_min` | 0.00024 | 0.0220 |
| 22 | `regime_agg_max` | 0.00014 | 0.0157 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_min` | 9.53 ⚠️ |
| `trend_pca_pc1` | 9.18 ⚠️ |
| `returns_pca_pc1` | 9.07 ⚠️ |
| `regime_agg_mean` | 8.98 ⚠️ |
| `regime_agg_max` | 8.87 ⚠️ |
| `swing_position_agg_min` | 3.80 ✅ |
| `momentum_agg_max` | 3.27 ✅ |
| `returns_agg_std` | 3.02 ✅ |
| `microstructure_pca_pc2` | 2.92 ✅ |
| `microstructure_agg_max` | 2.54 ✅ |
| `trend_agg_min` | 2.28 ✅ |
| `sequence_patterns_pca_pc2` | 2.07 ✅ |
| `trend_agg_range` | 1.98 ✅ |
| `multi_timeframe_pca_pc2` | 1.66 ✅ |
| `ichimoku_agg_range` | 1.59 ✅ |
| `multi_timeframe_agg_min` | 1.49 ✅ |
| `sequence_patterns_agg_std` | 1.49 ✅ |
| `swing_position_agg_range` | 1.39 ✅ |
| `regime_agg_min` | 1.34 ✅ |
| `volume_pca_pc1` | 1.26 ✅ |
| `time_agg_range` | 1.11 ✅ |
| `time_agg_min` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.00975, top_mi=0.1152, max_vif=9.53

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

![joint_regime_agg_mean](plots/joint_regime_agg_mean.png)

![joint_regime_agg_min](plots/joint_regime_agg_min.png)

![joint_returns_agg_min](plots/joint_returns_agg_min.png)
