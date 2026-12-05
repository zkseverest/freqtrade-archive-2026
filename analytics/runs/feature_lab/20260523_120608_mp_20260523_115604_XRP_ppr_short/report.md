# Feature Lab: mp_20260523_115604_XRP_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `regime_agg_std` | 0.02369 | 0.0582 |
| 2 | `trend_agg_min` | 0.01951 | 0.0000 |
| 3 | `macd_extended_agg_range` | 0.01012 | 0.0394 |
| 4 | `ichimoku_agg_range` | 0.00733 | 0.0530 |
| 5 | `returns_pca_pc2` | 0.00682 | 0.0385 |
| 6 | `returns_pca_pc1` | 0.00680 | 0.0189 |
| 7 | `multi_timeframe_agg_mean` | 0.00654 | 0.0087 |
| 8 | `multi_timeframe_pca_pc2` | 0.00627 | 0.0198 |
| 9 | `multi_timeframe_agg_max` | 0.00595 | 0.0109 |
| 10 | `time_agg_min` | 0.00574 | 0.0071 |
| 11 | `ichimoku_agg_min` | 0.00559 | 0.0029 |
| 12 | `multi_timeframe_pca_pc1` | 0.00552 | 0.0060 |
| 13 | `macd_extended_pca_pc2` | 0.00543 | 0.0000 |
| 14 | `swing_position_agg_min` | 0.00434 | 0.0000 |
| 15 | `microstructure_agg_mean` | 0.00348 | 0.0150 |
| 16 | `returns_agg_min` | 0.00278 | 0.0325 |
| 17 | `volatility_agg_mean` | 0.00188 | 0.0000 |
| 18 | `microstructure_agg_range` | 0.00186 | 0.0000 |
| 19 | `sequence_patterns_pca_pc2` | 0.00020 | 0.0157 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_max` | 9.72 ⚠️ |
| `returns_pca_pc1` | 7.45 ⚠️ |
| `multi_timeframe_agg_mean` | 7.22 ⚠️ |
| `returns_agg_min` | 5.62 ⚠️ |
| `ichimoku_agg_min` | 5.36 ⚠️ |
| `volatility_agg_mean` | 5.14 ⚠️ |
| `multi_timeframe_pca_pc2` | 3.86 ✅ |
| `microstructure_agg_mean` | 3.25 ✅ |
| `multi_timeframe_pca_pc1` | 3.21 ✅ |
| `swing_position_agg_min` | 3.07 ✅ |
| `ichimoku_agg_range` | 2.95 ✅ |
| `macd_extended_pca_pc2` | 2.64 ✅ |
| `microstructure_agg_range` | 2.53 ✅ |
| `trend_agg_min` | 1.98 ✅ |
| `regime_agg_std` | 1.89 ✅ |
| `returns_pca_pc2` | 1.80 ✅ |
| `sequence_patterns_pca_pc2` | 1.66 ✅ |
| `macd_extended_agg_range` | 1.62 ✅ |
| `time_agg_min` | 1.24 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.02369, top_mi=0.0582, max_vif=9.72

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

![joint_macd_extended_agg_range](plots/joint_macd_extended_agg_range.png)

![joint_regime_agg_std](plots/joint_regime_agg_std.png)

![joint_trend_agg_min](plots/joint_trend_agg_min.png)
