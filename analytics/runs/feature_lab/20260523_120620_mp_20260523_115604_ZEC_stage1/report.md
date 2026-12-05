# Feature Lab: mp_20260523_115604_ZEC_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ZEC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **68**
- After MI top-N: **68**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure_agg_max` | 0.01570 | 0.0196 |
| 2 | `multi_timeframe_agg_min` | 0.01453 | 0.2345 |
| 3 | `multi_timeframe_agg_std` | 0.00376 | 0.2842 |
| 4 | `swing_position_agg_std` | 0.00366 | 0.0101 |
| 5 | `volatility_agg_max` | 0.00364 | 0.0019 |
| 6 | `multi_timeframe_pca_pc1` | 0.00354 | 0.0478 |
| 7 | `macd_extended_pca_pc1` | 0.00269 | 0.0066 |
| 8 | `microstructure_pca_pc2` | 0.00243 | 0.0022 |
| 9 | `regime_agg_mean` | 0.00239 | 0.0000 |
| 10 | `microstructure_agg_range` | 0.00229 | 0.0220 |
| 11 | `macd_extended_agg_range` | 0.00168 | 0.0023 |
| 12 | `regime_agg_max` | 0.00141 | 0.0089 |
| 13 | `sequence_patterns_agg_range` | 0.00133 | 0.0011 |
| 14 | `ichimoku_agg_range` | 0.00105 | 0.0227 |
| 15 | `time_agg_min` | 0.00101 | 0.0284 |
| 16 | `returns_pca_pc2` | 0.00086 | 0.0000 |
| 17 | `time_pca_pc1` | 0.00043 | 0.0089 |
| 18 | `volatility_pca_pc2` | 0.00011 | 0.0089 |
| 19 | `ichimoku_agg_max` | 0.00006 | 0.0016 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_agg_max` | 8.37 ⚠️ |
| `regime_agg_mean` | 8.12 ⚠️ |
| `multi_timeframe_pca_pc1` | 7.36 ⚠️ |
| `multi_timeframe_agg_std` | 7.25 ⚠️ |
| `microstructure_agg_max` | 5.87 ⚠️ |
| `ichimoku_agg_max` | 5.75 ⚠️ |
| `microstructure_agg_range` | 4.15 ✅ |
| `volatility_pca_pc2` | 3.95 ✅ |
| `volatility_agg_max` | 3.78 ✅ |
| `ichimoku_agg_range` | 3.53 ✅ |
| `multi_timeframe_agg_min` | 2.49 ✅ |
| `microstructure_pca_pc2` | 2.26 ✅ |
| `swing_position_agg_std` | 2.15 ✅ |
| `macd_extended_agg_range` | 1.62 ✅ |
| `macd_extended_pca_pc1` | 1.60 ✅ |
| `sequence_patterns_agg_range` | 1.24 ✅ |
| `returns_pca_pc2` | 1.20 ✅ |
| `time_agg_min` | 1.15 ✅ |
| `time_pca_pc1` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.01570, top_mi=0.2842, max_vif=8.37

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

![joint_microstructure_agg_max](plots/joint_microstructure_agg_max.png)

![joint_multi_timeframe_agg_min](plots/joint_multi_timeframe_agg_min.png)

![joint_multi_timeframe_agg_std](plots/joint_multi_timeframe_agg_std.png)
