# Feature Lab: mp_20260523_115604_SUI_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns_pca_pc1` | 0.01550 | 0.0000 |
| 2 | `microstructure_agg_mean` | 0.01242 | 0.0502 |
| 3 | `multi_timeframe_pca_pc2` | 0.01029 | 0.0000 |
| 4 | `swing_position_agg_mean` | 0.00825 | 0.0085 |
| 5 | `volatility_agg_std` | 0.00760 | 0.0000 |
| 6 | `regime_agg_max` | 0.00611 | 0.0000 |
| 7 | `ichimoku_agg_min` | 0.00460 | 0.0000 |
| 8 | `microstructure_agg_range` | 0.00320 | 0.0036 |
| 9 | `time_pca_pc1` | 0.00218 | 0.0276 |
| 10 | `returns_agg_min` | 0.00162 | 0.0000 |
| 11 | `returns_pca_pc1` | 0.00160 | 0.0000 |
| 12 | `volatility_pca_pc1` | 0.00136 | 0.0000 |
| 13 | `swing_position_pca_pc2` | 0.00135 | 0.0493 |
| 14 | `regime_pca_pc1` | 0.00108 | 0.0000 |
| 15 | `multi_timeframe_agg_mean` | 0.00098 | 0.0297 |
| 16 | `multi_timeframe_agg_min` | 0.00054 | 0.0000 |
| 17 | `swing_position_agg_range` | 0.00044 | 0.0221 |
| 18 | `macd_extended_pca_pc1` | 0.00034 | 0.0057 |
| 19 | `macd_extended_pca_pc2` | 0.00029 | 0.0109 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_min` | 8.40 ⚠️ |
| `returns_pca_pc1` | 7.63 ⚠️ |
| `swing_position_agg_mean` | 5.77 ⚠️ |
| `swing_position_agg_range` | 5.17 ⚠️ |
| `volatility_agg_std` | 5.16 ⚠️ |
| `regime_pca_pc1` | 4.80 ✅ |
| `ichimoku_agg_min` | 4.70 ✅ |
| `volatility_pca_pc1` | 4.55 ✅ |
| `multi_timeframe_pca_pc2` | 4.10 ✅ |
| `swing_position_pca_pc2` | 3.43 ✅ |
| `macd_extended_pca_pc2` | 3.33 ✅ |
| `microstructure_agg_mean` | 3.10 ✅ |
| `multi_timeframe_agg_mean` | 2.93 ✅ |
| `regime_agg_max` | 2.68 ✅ |
| `sequence_patterns_pca_pc1` | 2.60 ✅ |
| `multi_timeframe_agg_min` | 2.44 ✅ |
| `microstructure_agg_range` | 2.15 ✅ |
| `macd_extended_pca_pc1` | 2.10 ✅ |
| `time_pca_pc1` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.01550, top_mi=0.0502, max_vif=8.40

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

![joint_microstructure_agg_mean](plots/joint_microstructure_agg_mean.png)

![joint_multi_timeframe_pca_pc2](plots/joint_multi_timeframe_pca_pc2.png)

![joint_sequence_patterns_pca_pc1](plots/joint_sequence_patterns_pca_pc1.png)
