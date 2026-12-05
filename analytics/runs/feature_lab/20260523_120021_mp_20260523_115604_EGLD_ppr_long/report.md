# Feature Lab: mp_20260523_115604_EGLD_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `EGLD/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `returns_pca_pc2` | 0.01434 | 0.0504 |
| 2 | `ichimoku_agg_range` | 0.01387 | 0.0081 |
| 3 | `volatility_agg_min` | 0.01363 | 0.0000 |
| 4 | `multi_timeframe_pca_pc2` | 0.01162 | 0.0561 |
| 5 | `trend_agg_range` | 0.00472 | 0.0121 |
| 6 | `ichimoku_agg_min` | 0.00463 | 0.0000 |
| 7 | `macd_extended_pca_pc1` | 0.00430 | 0.0000 |
| 8 | `time_pca_pc1` | 0.00348 | 0.0498 |
| 9 | `volatility_pca_pc1` | 0.00308 | 0.0408 |
| 10 | `sequence_patterns_pca_pc2` | 0.00274 | 0.0355 |
| 11 | `macd_extended_pca_pc2` | 0.00206 | 0.0471 |
| 12 | `time_agg_min` | 0.00187 | 0.0381 |
| 13 | `multi_timeframe_agg_mean` | 0.00135 | 0.0000 |
| 14 | `multi_timeframe_agg_min` | 0.00126 | 0.0421 |
| 15 | `time_pca_pc2` | 0.00108 | 0.0100 |
| 16 | `returns_agg_mean` | 0.00091 | 0.0104 |
| 17 | `sequence_patterns_agg_min` | 0.00087 | 0.0146 |
| 18 | `swing_position_agg_range` | 0.00041 | 0.0688 |
| 19 | `volume_agg_max` | 0.00033 | 0.0364 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_agg_min` | 7.70 ⚠️ |
| `returns_agg_mean` | 5.69 ⚠️ |
| `macd_extended_pca_pc2` | 4.85 ✅ |
| `volatility_pca_pc1` | 3.84 ✅ |
| `multi_timeframe_pca_pc2` | 3.72 ✅ |
| `ichimoku_agg_range` | 3.53 ✅ |
| `multi_timeframe_agg_mean` | 3.47 ✅ |
| `volume_agg_max` | 2.92 ✅ |
| `multi_timeframe_agg_min` | 2.26 ✅ |
| `returns_pca_pc2` | 2.21 ✅ |
| `volatility_agg_min` | 2.01 ✅ |
| `sequence_patterns_pca_pc2` | 1.99 ✅ |
| `swing_position_agg_range` | 1.82 ✅ |
| `sequence_patterns_agg_min` | 1.73 ✅ |
| `trend_agg_range` | 1.67 ✅ |
| `macd_extended_pca_pc1` | 1.37 ✅ |
| `time_pca_pc2` | 1.20 ✅ |
| `time_pca_pc1` | 1.14 ✅ |
| `time_agg_min` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.01434, top_mi=0.0688, max_vif=7.70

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

![joint_ichimoku_agg_range](plots/joint_ichimoku_agg_range.png)

![joint_returns_pca_pc2](plots/joint_returns_pca_pc2.png)

![joint_volatility_agg_min](plots/joint_volatility_agg_min.png)
