# Feature Lab: mp_20260523_115604_SOL_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SOL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **67**
- After MI top-N: **67**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_agg_min` | 0.05874 | 0.0190 |
| 2 | `microstructure_agg_range` | 0.02488 | 0.0079 |
| 3 | `trend_agg_min` | 0.01304 | 0.0090 |
| 4 | `multi_timeframe_pca_pc1` | 0.00713 | 0.1241 |
| 5 | `time_agg_range` | 0.00678 | 0.0225 |
| 6 | `multi_timeframe_agg_mean` | 0.00673 | 0.0279 |
| 7 | `swing_position_agg_range` | 0.00556 | 0.0124 |
| 8 | `ichimoku_agg_max` | 0.00500 | 0.0000 |
| 9 | `multi_timeframe_pca_pc2` | 0.00436 | 0.0135 |
| 10 | `macd_extended_agg_min` | 0.00352 | 0.0000 |
| 11 | `time_agg_min` | 0.00296 | 0.0402 |
| 12 | `multi_timeframe_agg_range` | 0.00273 | 0.4236 |
| 13 | `time_pca_pc1` | 0.00250 | 0.0107 |
| 14 | `momentum_agg_max` | 0.00239 | 0.0060 |
| 15 | `volume_agg_max` | 0.00175 | 0.0080 |
| 16 | `volatility_agg_range` | 0.00094 | 0.0056 |
| 17 | `regime_agg_min` | 0.00051 | 0.0223 |
| 18 | `returns_agg_range` | 0.00034 | 0.0096 |
| 19 | `microstructure_pca_pc2` | 0.00033 | 0.0007 |
| 20 | `sequence_patterns_pca_pc2` | 0.00013 | 0.0130 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_range` | 8.22 ⚠️ |
| `multi_timeframe_agg_mean` | 5.54 ⚠️ |
| `trend_agg_min` | 3.88 ✅ |
| `ichimoku_agg_max` | 3.17 ✅ |
| `multi_timeframe_pca_pc1` | 3.15 ✅ |
| `volatility_agg_range` | 3.15 ✅ |
| `macd_extended_agg_min` | 2.88 ✅ |
| `multi_timeframe_pca_pc2` | 2.70 ✅ |
| `microstructure_pca_pc2` | 2.16 ✅ |
| `swing_position_agg_range` | 2.03 ✅ |
| `microstructure_agg_range` | 1.80 ✅ |
| `returns_agg_range` | 1.63 ✅ |
| `momentum_agg_max` | 1.59 ✅ |
| `sequence_patterns_pca_pc2` | 1.49 ✅ |
| `volume_agg_min` | 1.45 ✅ |
| `time_pca_pc1` | 1.45 ✅ |
| `time_agg_range` | 1.37 ✅ |
| `regime_agg_min` | 1.25 ✅ |
| `volume_agg_max` | 1.18 ✅ |
| `time_agg_min` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.05874, top_mi=0.4236, max_vif=8.22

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

![joint_microstructure_agg_range](plots/joint_microstructure_agg_range.png)

![joint_trend_agg_min](plots/joint_trend_agg_min.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
