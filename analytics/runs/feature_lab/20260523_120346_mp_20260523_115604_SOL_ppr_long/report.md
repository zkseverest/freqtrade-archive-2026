# Feature Lab: mp_20260523_115604_SOL_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SOL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_agg_min` | 0.03989 | 0.0396 |
| 2 | `multi_timeframe_pca_pc2` | 0.03807 | 0.0000 |
| 3 | `regime_agg_min` | 0.03588 | 0.0000 |
| 4 | `regime_pca_pc1` | 0.01978 | 0.0496 |
| 5 | `macd_extended_pca_pc2` | 0.01556 | 0.0264 |
| 6 | `sequence_patterns_agg_mean` | 0.01160 | 0.0543 |
| 7 | `macd_extended_agg_range` | 0.01029 | 0.0000 |
| 8 | `volume_pca_pc1` | 0.01008 | 0.0207 |
| 9 | `time_pca_pc2` | 0.00980 | 0.0140 |
| 10 | `returns_agg_max` | 0.00867 | 0.1175 |
| 11 | `time_pca_pc1` | 0.00703 | 0.0121 |
| 12 | `swing_position_agg_range` | 0.00593 | 0.0000 |
| 13 | `trend_agg_mean` | 0.00492 | 0.0129 |
| 14 | `returns_agg_range` | 0.00349 | 0.0378 |
| 15 | `momentum_agg_min` | 0.00306 | 0.0000 |
| 16 | `regime_pca_pc2` | 0.00257 | 0.0518 |
| 17 | `microstructure_pca_pc2` | 0.00245 | 0.0000 |
| 18 | `time_agg_min` | 0.00223 | 0.0035 |
| 19 | `volume_agg_max` | 0.00215 | 0.0617 |
| 20 | `sequence_patterns_agg_range` | 0.00209 | 0.0003 |
| 21 | `volatility_agg_range` | 0.00049 | 0.0000 |
| 22 | `volatility_agg_min` | 0.00038 | 0.0017 |
| 23 | `multi_timeframe_agg_max` | 0.00015 | 0.0539 |
| 24 | `sequence_patterns_pca_pc2` | 0.00009 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_max` | 9.95 ⚠️ |
| `regime_pca_pc1` | 7.43 ⚠️ |
| `multi_timeframe_agg_max` | 6.19 ⚠️ |
| `returns_agg_range` | 5.36 ⚠️ |
| `microstructure_pca_pc2` | 4.60 ✅ |
| `trend_agg_mean` | 3.34 ✅ |
| `macd_extended_pca_pc2` | 3.33 ✅ |
| `volatility_agg_range` | 3.18 ✅ |
| `regime_pca_pc2` | 2.86 ✅ |
| `multi_timeframe_pca_pc2` | 2.38 ✅ |
| `volume_pca_pc1` | 2.01 ✅ |
| `macd_extended_agg_range` | 1.83 ✅ |
| `sequence_patterns_agg_mean` | 1.79 ✅ |
| `regime_agg_min` | 1.77 ✅ |
| `momentum_agg_min` | 1.66 ✅ |
| `volatility_agg_min` | 1.57 ✅ |
| `time_pca_pc1` | 1.49 ✅ |
| `swing_position_agg_range` | 1.49 ✅ |
| `sequence_patterns_pca_pc2` | 1.47 ✅ |
| `sequence_patterns_agg_range` | 1.40 ✅ |
| `volume_agg_min` | 1.37 ✅ |
| `time_agg_min` | 1.28 ✅ |
| `time_pca_pc2` | 1.23 ✅ |
| `volume_agg_max` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.03989, top_mi=0.1175, max_vif=9.95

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

![joint_multi_timeframe_pca_pc2](plots/joint_multi_timeframe_pca_pc2.png)

![joint_regime_agg_min](plots/joint_regime_agg_min.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
