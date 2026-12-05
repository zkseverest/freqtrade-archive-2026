# Feature Lab: mp_20260523_115604_BTC_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **71**
- After MI top-N: **71**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `microstructure_pca_pc1` | 0.05647 | 0.0000 |
| 2 | `time_pca_pc2` | 0.04218 | 0.0786 |
| 3 | `time_agg_min` | 0.01332 | 0.0109 |
| 4 | `macd_extended_pca_pc1` | 0.00878 | 0.0000 |
| 5 | `momentum_agg_range` | 0.00860 | 0.0000 |
| 6 | `macd_extended_agg_range` | 0.00838 | 0.0000 |
| 7 | `ichimoku_agg_max` | 0.00751 | 0.0259 |
| 8 | `time_pca_pc1` | 0.00565 | 0.0072 |
| 9 | `time_agg_range` | 0.00494 | 0.0829 |
| 10 | `returns_agg_std` | 0.00455 | 0.0000 |
| 11 | `trend_agg_range` | 0.00421 | 0.0239 |
| 12 | `sequence_patterns_agg_mean` | 0.00367 | 0.0000 |
| 13 | `microstructure_agg_mean` | 0.00355 | 0.0000 |
| 14 | `volatility_agg_range` | 0.00307 | 0.0405 |
| 15 | `regime_pca_pc2` | 0.00253 | 0.0519 |
| 16 | `sequence_patterns_pca_pc2` | 0.00221 | 0.0126 |
| 17 | `multi_timeframe_pca_pc2` | 0.00195 | 0.0190 |
| 18 | `macd_extended_pca_pc2` | 0.00180 | 0.0000 |
| 19 | `returns_agg_max` | 0.00058 | 0.0015 |
| 20 | `sequence_patterns_pca_pc1` | 0.00040 | 0.0160 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_max` | 7.61 ⚠️ |
| `microstructure_pca_pc1` | 7.26 ⚠️ |
| `microstructure_agg_mean` | 5.63 ⚠️ |
| `sequence_patterns_pca_pc1` | 5.46 ⚠️ |
| `sequence_patterns_agg_mean` | 4.55 ✅ |
| `returns_agg_std` | 3.96 ✅ |
| `volatility_agg_range` | 3.48 ✅ |
| `trend_agg_range` | 3.17 ✅ |
| `time_agg_range` | 3.09 ✅ |
| `macd_extended_pca_pc1` | 3.04 ✅ |
| `regime_pca_pc2` | 2.85 ✅ |
| `macd_extended_agg_range` | 2.79 ✅ |
| `time_pca_pc2` | 2.71 ✅ |
| `multi_timeframe_pca_pc2` | 2.68 ✅ |
| `time_pca_pc1` | 2.43 ✅ |
| `momentum_agg_range` | 2.26 ✅ |
| `ichimoku_agg_max` | 2.24 ✅ |
| `macd_extended_pca_pc2` | 2.00 ✅ |
| `time_agg_min` | 1.43 ✅ |
| `sequence_patterns_pca_pc2` | 1.23 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.05647, top_mi=0.0829, max_vif=7.61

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

![joint_microstructure_pca_pc1](plots/joint_microstructure_pca_pc1.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)

![joint_time_pca_pc2](plots/joint_time_pca_pc2.png)
