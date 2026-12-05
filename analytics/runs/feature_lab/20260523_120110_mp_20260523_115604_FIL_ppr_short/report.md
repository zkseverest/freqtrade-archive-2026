# Feature Lab: mp_20260523_115604_FIL_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `FIL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `multi_timeframe_pca_pc1` | 0.03958 | 0.0075 |
| 2 | `macd_extended_pca_pc1` | 0.02073 | 0.0256 |
| 3 | `multi_timeframe_agg_mean` | 0.02007 | 0.0121 |
| 4 | `time_pca_pc1` | 0.01523 | 0.0097 |
| 5 | `ichimoku_pca_pc2` | 0.00954 | 0.0473 |
| 6 | `sequence_patterns_pca_pc2` | 0.00587 | 0.0267 |
| 7 | `volatility_agg_min` | 0.00565 | 0.0179 |
| 8 | `microstructure_pca_pc2` | 0.00535 | 0.0000 |
| 9 | `returns_pca_pc2` | 0.00461 | 0.0000 |
| 10 | `returns_pca_pc1` | 0.00454 | 0.0000 |
| 11 | `microstructure_agg_range` | 0.00372 | 0.0000 |
| 12 | `regime_pca_pc2` | 0.00365 | 0.0726 |
| 13 | `regime_pca_pc1` | 0.00345 | 0.0000 |
| 14 | `volatility_agg_range` | 0.00319 | 0.0589 |
| 15 | `sequence_patterns_agg_std` | 0.00318 | 0.0000 |
| 16 | `ichimoku_agg_max` | 0.00269 | 0.0095 |
| 17 | `macd_extended_agg_min` | 0.00255 | 0.0069 |
| 18 | `momentum_agg_max` | 0.00214 | 0.0445 |
| 19 | `sequence_patterns_agg_min` | 0.00183 | 0.0468 |
| 20 | `swing_position_agg_std` | 0.00182 | 0.0000 |
| 21 | `time_agg_range` | 0.00164 | 0.0574 |
| 22 | `multi_timeframe_pca_pc2` | 0.00139 | 0.0000 |
| 23 | `regime_agg_std` | 0.00122 | 0.0000 |
| 24 | `microstructure_agg_max` | 0.00118 | 0.0000 |
| 25 | `multi_timeframe_agg_range` | 0.00036 | 0.0000 |
| 26 | `sequence_patterns_pca_pc1` | 0.00031 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `sequence_patterns_pca_pc1` | 8.45 ⚠️ |
| `returns_pca_pc1` | 8.09 ⚠️ |
| `regime_pca_pc2` | 7.59 ⚠️ |
| `multi_timeframe_agg_range` | 7.24 ⚠️ |
| `microstructure_pca_pc2` | 6.44 ⚠️ |
| `multi_timeframe_pca_pc1` | 6.16 ⚠️ |
| `regime_agg_std` | 5.18 ⚠️ |
| `multi_timeframe_pca_pc2` | 4.99 ✅ |
| `regime_pca_pc1` | 4.96 ✅ |
| `momentum_agg_max` | 4.63 ✅ |
| `sequence_patterns_agg_min` | 4.63 ✅ |
| `microstructure_agg_max` | 4.55 ✅ |
| `microstructure_agg_range` | 4.27 ✅ |
| `multi_timeframe_agg_mean` | 3.83 ✅ |
| `swing_position_agg_std` | 3.67 ✅ |
| `macd_extended_agg_min` | 3.50 ✅ |
| `volatility_agg_range` | 3.26 ✅ |
| `ichimoku_pca_pc2` | 2.87 ✅ |
| `ichimoku_agg_max` | 2.80 ✅ |
| `sequence_patterns_pca_pc2` | 2.40 ✅ |
| `returns_pca_pc2` | 2.17 ✅ |
| `volatility_agg_min` | 2.09 ✅ |
| `macd_extended_pca_pc1` | 1.82 ✅ |
| `sequence_patterns_agg_std` | 1.56 ✅ |
| `time_agg_range` | 1.41 ✅ |
| `time_pca_pc1` | 1.38 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.03958, top_mi=0.0726, max_vif=8.45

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

![joint_multi_timeframe_agg_mean](plots/joint_multi_timeframe_agg_mean.png)

![joint_multi_timeframe_pca_pc1](plots/joint_multi_timeframe_pca_pc1.png)
