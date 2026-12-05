# Feature Lab: mp_20260523_115604_ATOM_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ATOM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `macd_extended_pca_pc1` | 0.02564 | 0.0000 |
| 2 | `sequence_patterns_agg_range` | 0.01991 | 0.0467 |
| 3 | `microstructure_agg_range` | 0.01917 | 0.0093 |
| 4 | `volatility_agg_min` | 0.00832 | 0.0551 |
| 5 | `multi_timeframe_agg_range` | 0.00482 | 0.0000 |
| 6 | `macd_extended_agg_range` | 0.00459 | 0.0000 |
| 7 | `sequence_patterns_agg_mean` | 0.00419 | 0.0000 |
| 8 | `returns_pca_pc2` | 0.00417 | 0.0179 |
| 9 | `multi_timeframe_pca_pc2` | 0.00328 | 0.0000 |
| 10 | `returns_agg_max` | 0.00210 | 0.0245 |
| 11 | `microstructure_agg_max` | 0.00172 | 0.0000 |
| 12 | `trend_agg_range` | 0.00150 | 0.0140 |
| 13 | `multi_timeframe_agg_min` | 0.00149 | 0.0000 |
| 14 | `microstructure_pca_pc1` | 0.00130 | 0.0118 |
| 15 | `sequence_patterns_pca_pc1` | 0.00127 | 0.0414 |
| 16 | `regime_pca_pc1` | 0.00113 | 0.0106 |
| 17 | `macd_extended_agg_min` | 0.00088 | 0.0005 |
| 18 | `trend_agg_min` | 0.00029 | 0.0000 |
| 19 | `volatility_agg_std` | 0.00009 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure_pca_pc1` | 6.23 ⚠️ |
| `multi_timeframe_agg_range` | 5.92 ⚠️ |
| `macd_extended_agg_min` | 5.25 ⚠️ |
| `returns_agg_max` | 5.14 ⚠️ |
| `microstructure_agg_max` | 4.66 ✅ |
| `sequence_patterns_pca_pc1` | 4.62 ✅ |
| `regime_pca_pc1` | 4.60 ✅ |
| `volatility_agg_std` | 3.16 ✅ |
| `sequence_patterns_agg_mean` | 3.16 ✅ |
| `multi_timeframe_pca_pc2` | 2.98 ✅ |
| `trend_agg_range` | 2.93 ✅ |
| `microstructure_agg_range` | 2.87 ✅ |
| `trend_agg_min` | 2.71 ✅ |
| `multi_timeframe_agg_min` | 2.01 ✅ |
| `returns_pca_pc2` | 1.96 ✅ |
| `macd_extended_agg_range` | 1.68 ✅ |
| `sequence_patterns_agg_range` | 1.67 ✅ |
| `macd_extended_pca_pc1` | 1.64 ✅ |
| `volatility_agg_min` | 1.40 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.02564, top_mi=0.0551, max_vif=6.23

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

![joint_microstructure_agg_range](plots/joint_microstructure_agg_range.png)

![joint_sequence_patterns_agg_range](plots/joint_sequence_patterns_agg_range.png)
