# Feature Lab: mp_20260523_115604_XLM_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XLM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **62**
- After MI top-N: **62**
- After permutation importance: **26**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_pca_pc2` | 0.01604 | 0.0070 |
| 2 | `trend_agg_max` | 0.01422 | 0.0030 |
| 3 | `sequence_patterns_agg_range` | 0.01183 | 0.0000 |
| 4 | `swing_position_agg_std` | 0.01105 | 0.0445 |
| 5 | `momentum_agg_max` | 0.00926 | 0.0464 |
| 6 | `volume_pca_pc1` | 0.00912 | 0.0000 |
| 7 | `sequence_patterns_agg_std` | 0.00786 | 0.0238 |
| 8 | `multi_timeframe_pca_pc2` | 0.00589 | 0.0000 |
| 9 | `returns_agg_range` | 0.00492 | 0.0000 |
| 10 | `volume_pca_pc2` | 0.00489 | 0.0049 |
| 11 | `swing_position_agg_min` | 0.00449 | 0.0701 |
| 12 | `time_agg_min` | 0.00439 | 0.0800 |
| 13 | `swing_position_agg_mean` | 0.00427 | 0.0089 |
| 14 | `returns_agg_min` | 0.00411 | 0.0006 |
| 15 | `time_pca_pc1` | 0.00397 | 0.0000 |
| 16 | `regime_agg_range` | 0.00368 | 0.0000 |
| 17 | `returns_pca_pc2` | 0.00343 | 0.0000 |
| 18 | `microstructure_agg_max` | 0.00218 | 0.0052 |
| 19 | `microstructure_agg_min` | 0.00136 | 0.0402 |
| 20 | `sequence_patterns_pca_pc1` | 0.00127 | 0.0004 |
| 21 | `macd_extended_pca_pc1` | 0.00123 | 0.0000 |
| 22 | `time_agg_range` | 0.00110 | 0.0091 |
| 23 | `multi_timeframe_agg_range` | 0.00096 | 0.0000 |
| 24 | `volatility_agg_max` | 0.00093 | 0.0000 |
| 25 | `macd_extended_pca_pc2` | 0.00087 | 0.0204 |
| 26 | `swing_position_pca_pc2` | 0.00059 | 0.0332 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position_agg_mean` | 9.07 ⚠️ |
| `multi_timeframe_agg_range` | 8.80 ⚠️ |
| `regime_pca_pc2` | 8.62 ⚠️ |
| `swing_position_agg_std` | 8.54 ⚠️ |
| `returns_agg_min` | 6.95 ⚠️ |
| `momentum_agg_max` | 6.46 ⚠️ |
| `volatility_agg_max` | 5.93 ⚠️ |
| `swing_position_pca_pc2` | 5.92 ⚠️ |
| `swing_position_agg_min` | 5.48 ⚠️ |
| `volume_pca_pc2` | 5.26 ⚠️ |
| `sequence_patterns_agg_std` | 4.57 ✅ |
| `microstructure_agg_max` | 4.47 ✅ |
| `macd_extended_pca_pc2` | 4.43 ✅ |
| `sequence_patterns_agg_range` | 4.18 ✅ |
| `sequence_patterns_pca_pc1` | 3.64 ✅ |
| `returns_agg_range` | 3.52 ✅ |
| `multi_timeframe_pca_pc2` | 2.66 ✅ |
| `microstructure_agg_min` | 2.61 ✅ |
| `volume_pca_pc1` | 2.45 ✅ |
| `trend_agg_max` | 2.19 ✅ |
| `regime_agg_range` | 2.09 ✅ |
| `returns_pca_pc2` | 2.08 ✅ |
| `macd_extended_pca_pc1` | 1.80 ✅ |
| `time_agg_range` | 1.60 ✅ |
| `time_pca_pc1` | 1.56 ✅ |
| `time_agg_min` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.01604, top_mi=0.0800, max_vif=9.07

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

![joint_regime_pca_pc2](plots/joint_regime_pca_pc2.png)

![joint_sequence_patterns_agg_range](plots/joint_sequence_patterns_agg_range.png)

![joint_trend_agg_max](plots/joint_trend_agg_max.png)
