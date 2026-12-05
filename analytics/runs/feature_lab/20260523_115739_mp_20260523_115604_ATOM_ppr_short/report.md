# Feature Lab: mp_20260523_115604_ATOM_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ATOM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns_agg_std` | 0.01793 | 0.0548 |
| 2 | `ichimoku_pca_pc1` | 0.01508 | 0.0000 |
| 3 | `multi_timeframe_pca_pc1` | 0.01276 | 0.0464 |
| 4 | `sequence_patterns_agg_range` | 0.00791 | 0.0000 |
| 5 | `microstructure_agg_min` | 0.00723 | 0.0000 |
| 6 | `momentum_agg_min` | 0.00644 | 0.0000 |
| 7 | `macd_extended_agg_min` | 0.00618 | 0.0057 |
| 8 | `volume_agg_min` | 0.00524 | 0.0000 |
| 9 | `time_pca_pc2` | 0.00483 | 0.0000 |
| 10 | `time_agg_range` | 0.00466 | 0.0000 |
| 11 | `macd_extended_pca_pc2` | 0.00342 | 0.0163 |
| 12 | `swing_position_agg_std` | 0.00339 | 0.0441 |
| 13 | `volatility_agg_std` | 0.00272 | 0.0000 |
| 14 | `swing_position_agg_min` | 0.00230 | 0.0000 |
| 15 | `trend_agg_range` | 0.00218 | 0.0167 |
| 16 | `sequence_patterns_agg_min` | 0.00217 | 0.0000 |
| 17 | `trend_agg_min` | 0.00156 | 0.0401 |
| 18 | `volatility_agg_min` | 0.00122 | 0.0000 |
| 19 | `momentum_agg_max` | 0.00122 | 0.0000 |
| 20 | `regime_agg_min` | 0.00095 | 0.0000 |
| 21 | `microstructure_agg_range` | 0.00064 | 0.0103 |
| 22 | `volume_agg_max` | 0.00051 | 0.0000 |
| 23 | `returns_pca_pc2` | 0.00029 | 0.0184 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_pca_pc1` | 8.01 ⚠️ |
| `macd_extended_pca_pc2` | 7.47 ⚠️ |
| `macd_extended_agg_min` | 5.92 ⚠️ |
| `swing_position_agg_min` | 3.81 ✅ |
| `momentum_agg_max` | 3.79 ✅ |
| `returns_agg_std` | 3.45 ✅ |
| `multi_timeframe_pca_pc1` | 3.09 ✅ |
| `microstructure_agg_min` | 2.98 ✅ |
| `volatility_agg_std` | 2.98 ✅ |
| `volume_agg_max` | 2.94 ✅ |
| `trend_agg_min` | 2.54 ✅ |
| `sequence_patterns_agg_min` | 2.32 ✅ |
| `trend_agg_range` | 2.01 ✅ |
| `volatility_agg_min` | 1.99 ✅ |
| `microstructure_agg_range` | 1.97 ✅ |
| `returns_pca_pc2` | 1.81 ✅ |
| `swing_position_agg_std` | 1.76 ✅ |
| `time_pca_pc2` | 1.74 ✅ |
| `momentum_agg_min` | 1.73 ✅ |
| `time_agg_range` | 1.66 ✅ |
| `volume_agg_min` | 1.38 ✅ |
| `sequence_patterns_agg_range` | 1.31 ✅ |
| `regime_agg_min` | 1.25 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.01793, top_mi=0.0548, max_vif=8.01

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

![joint_ichimoku_pca_pc1](plots/joint_ichimoku_pca_pc1.png)

![joint_multi_timeframe_pca_pc1](plots/joint_multi_timeframe_pca_pc1.png)

![joint_returns_agg_std](plots/joint_returns_agg_std.png)
