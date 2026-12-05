# Feature Lab: mp_20260523_115604_SUSHI_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUSHI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_agg_min` | 0.02011 | 0.0561 |
| 2 | `returns_agg_range` | 0.01295 | 0.0094 |
| 3 | `returns_agg_std` | 0.00865 | 0.0000 |
| 4 | `macd_extended_agg_range` | 0.00511 | 0.0008 |
| 5 | `regime_agg_mean` | 0.00434 | 0.0009 |
| 6 | `multi_timeframe_agg_min` | 0.00406 | 0.1057 |
| 7 | `ichimoku_agg_min` | 0.00392 | 0.0072 |
| 8 | `momentum_agg_max` | 0.00386 | 0.0034 |
| 9 | `volatility_agg_min` | 0.00321 | 0.0279 |
| 10 | `multi_timeframe_pca_pc1` | 0.00248 | 0.0739 |
| 11 | `multi_timeframe_agg_range` | 0.00241 | 0.4046 |
| 12 | `returns_pca_pc1` | 0.00180 | 0.0111 |
| 13 | `time_agg_min` | 0.00162 | 0.0211 |
| 14 | `macd_extended_pca_pc1` | 0.00157 | 0.0075 |
| 15 | `volatility_agg_range` | 0.00103 | 0.0000 |
| 16 | `microstructure_pca_pc2` | 0.00059 | 0.0078 |
| 17 | `returns_agg_min` | 0.00041 | 0.0016 |
| 18 | `sequence_patterns_pca_pc2` | 0.00007 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_min` | 9.82 ⚠️ |
| `returns_agg_range` | 8.02 ⚠️ |
| `returns_pca_pc1` | 7.15 ⚠️ |
| `returns_agg_std` | 7.00 ⚠️ |
| `multi_timeframe_agg_range` | 5.09 ⚠️ |
| `multi_timeframe_pca_pc1` | 4.77 ✅ |
| `momentum_agg_max` | 3.39 ✅ |
| `ichimoku_agg_min` | 2.65 ✅ |
| `multi_timeframe_agg_min` | 2.58 ✅ |
| `microstructure_pca_pc2` | 2.26 ✅ |
| `volatility_agg_min` | 2.15 ✅ |
| `sequence_patterns_pca_pc2` | 1.98 ✅ |
| `macd_extended_pca_pc1` | 1.74 ✅ |
| `regime_agg_mean` | 1.70 ✅ |
| `volatility_agg_range` | 1.57 ✅ |
| `macd_extended_agg_range` | 1.44 ✅ |
| `volume_agg_min` | 1.29 ✅ |
| `time_agg_min` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.02011, top_mi=0.4046, max_vif=9.82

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

![joint_returns_agg_range](plots/joint_returns_agg_range.png)

![joint_returns_agg_std](plots/joint_returns_agg_std.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
