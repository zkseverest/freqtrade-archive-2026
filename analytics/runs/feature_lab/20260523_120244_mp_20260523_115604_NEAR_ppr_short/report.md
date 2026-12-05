# Feature Lab: mp_20260523_115604_NEAR_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `NEAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **26**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_agg_min` | 0.02802 | 0.0586 |
| 2 | `sequence_patterns_pca_pc1` | 0.01456 | 0.0000 |
| 3 | `ichimoku_pca_pc2` | 0.01234 | 0.0122 |
| 4 | `volatility_agg_range` | 0.01192 | 0.1012 |
| 5 | `swing_position_agg_range` | 0.01027 | 0.0130 |
| 6 | `volatility_pca_pc1` | 0.00809 | 0.0501 |
| 7 | `sequence_patterns_agg_mean` | 0.00755 | 0.0000 |
| 8 | `trend_agg_max` | 0.00644 | 0.0000 |
| 9 | `sequence_patterns_agg_std` | 0.00610 | 0.0202 |
| 10 | `microstructure_pca_pc1` | 0.00572 | 0.0000 |
| 11 | `trend_agg_min` | 0.00559 | 0.0771 |
| 12 | `returns_pca_pc2` | 0.00483 | 0.0506 |
| 13 | `returns_agg_range` | 0.00468 | 0.0000 |
| 14 | `swing_position_agg_mean` | 0.00436 | 0.0426 |
| 15 | `regime_pca_pc2` | 0.00432 | 0.0096 |
| 16 | `multi_timeframe_pca_pc1` | 0.00390 | 0.0000 |
| 17 | `ichimoku_agg_min` | 0.00312 | 0.0480 |
| 18 | `multi_timeframe_agg_mean` | 0.00255 | 0.0349 |
| 19 | `ichimoku_agg_max` | 0.00242 | 0.0000 |
| 20 | `volatility_pca_pc2` | 0.00238 | 0.0026 |
| 21 | `macd_extended_pca_pc2` | 0.00133 | 0.0000 |
| 22 | `time_agg_min` | 0.00129 | 0.0000 |
| 23 | `momentum_agg_max` | 0.00078 | 0.0000 |
| 24 | `microstructure_agg_min` | 0.00069 | 0.0000 |
| 25 | `multi_timeframe_agg_min` | 0.00030 | 0.0000 |
| 26 | `sequence_patterns_agg_min` | 0.00013 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_pca_pc2` | 9.61 ⚠️ |
| `volatility_agg_range` | 8.90 ⚠️ |
| `volatility_pca_pc2` | 8.79 ⚠️ |
| `multi_timeframe_pca_pc1` | 8.69 ⚠️ |
| `sequence_patterns_pca_pc1` | 8.32 ⚠️ |
| `ichimoku_agg_min` | 6.89 ⚠️ |
| `volatility_pca_pc1` | 6.76 ⚠️ |
| `microstructure_pca_pc1` | 6.19 ⚠️ |
| `momentum_agg_max` | 5.42 ⚠️ |
| `multi_timeframe_agg_mean` | 5.35 ⚠️ |
| `sequence_patterns_agg_min` | 5.30 ⚠️ |
| `macd_extended_pca_pc2` | 4.26 ✅ |
| `microstructure_agg_min` | 4.23 ✅ |
| `swing_position_agg_mean` | 4.10 ✅ |
| `swing_position_agg_range` | 3.67 ✅ |
| `multi_timeframe_agg_min` | 3.67 ✅ |
| `trend_agg_max` | 3.37 ✅ |
| `ichimoku_agg_max` | 3.10 ✅ |
| `ichimoku_pca_pc2` | 2.88 ✅ |
| `sequence_patterns_agg_std` | 2.57 ✅ |
| `trend_agg_min` | 2.37 ✅ |
| `sequence_patterns_agg_mean` | 1.96 ✅ |
| `returns_agg_range` | 1.95 ✅ |
| `returns_pca_pc2` | 1.81 ✅ |
| `regime_agg_min` | 1.79 ✅ |
| `time_agg_min` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.02802, top_mi=0.1012, max_vif=9.61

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

![joint_ichimoku_pca_pc2](plots/joint_ichimoku_pca_pc2.png)

![joint_regime_agg_min](plots/joint_regime_agg_min.png)

![joint_sequence_patterns_pca_pc1](plots/joint_sequence_patterns_pca_pc1.png)
