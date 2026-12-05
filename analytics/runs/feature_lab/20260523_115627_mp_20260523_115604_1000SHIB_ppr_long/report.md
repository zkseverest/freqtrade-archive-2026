# Feature Lab: mp_20260523_115604_1000SHIB_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **67**
- After MI top-N: **67**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns_pca_pc2` | 0.02522 | 0.0005 |
| 2 | `time_pca_pc1` | 0.01519 | 0.0406 |
| 3 | `swing_position_pca_pc2` | 0.01488 | 0.0112 |
| 4 | `sequence_patterns_pca_pc2` | 0.01143 | 0.0411 |
| 5 | `returns_agg_std` | 0.00832 | 0.0373 |
| 6 | `macd_extended_agg_range` | 0.00813 | 0.0000 |
| 7 | `sequence_patterns_agg_min` | 0.00778 | 0.0097 |
| 8 | `multi_timeframe_pca_pc1` | 0.00771 | 0.0000 |
| 9 | `time_agg_range` | 0.00704 | 0.0298 |
| 10 | `time_pca_pc2` | 0.00635 | 0.0000 |
| 11 | `regime_pca_pc2` | 0.00580 | 0.0299 |
| 12 | `sequence_patterns_agg_mean` | 0.00464 | 0.0036 |
| 13 | `sequence_patterns_agg_range` | 0.00446 | 0.0000 |
| 14 | `trend_agg_min` | 0.00341 | 0.0000 |
| 15 | `swing_position_agg_range` | 0.00322 | 0.0000 |
| 16 | `returns_agg_range` | 0.00259 | 0.1146 |
| 17 | `volume_pca_pc2` | 0.00213 | 0.0000 |
| 18 | `volume_agg_max` | 0.00203 | 0.0027 |
| 19 | `momentum_agg_range` | 0.00184 | 0.0000 |
| 20 | `microstructure_agg_max` | 0.00129 | 0.0113 |
| 21 | `microstructure_agg_mean` | 0.00128 | 0.0253 |
| 22 | `multi_timeframe_agg_min` | 0.00074 | 0.0073 |
| 23 | `ichimoku_pca_pc2` | 0.00069 | 0.0312 |
| 24 | `volatility_pca_pc2` | 0.00022 | 0.0180 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volume_pca_pc2` | 7.22 ⚠️ |
| `returns_agg_range` | 7.11 ⚠️ |
| `returns_agg_std` | 6.74 ⚠️ |
| `volatility_pca_pc2` | 6.28 ⚠️ |
| `volume_agg_max` | 5.53 ⚠️ |
| `multi_timeframe_pca_pc1` | 5.44 ⚠️ |
| `microstructure_agg_mean` | 4.23 ✅ |
| `swing_position_pca_pc2` | 4.12 ✅ |
| `regime_pca_pc2` | 3.47 ✅ |
| `multi_timeframe_agg_min` | 3.46 ✅ |
| `microstructure_agg_max` | 3.11 ✅ |
| `sequence_patterns_agg_mean` | 2.95 ✅ |
| `trend_agg_min` | 2.85 ✅ |
| `sequence_patterns_agg_min` | 2.73 ✅ |
| `time_agg_range` | 2.45 ✅ |
| `time_pca_pc2` | 2.34 ✅ |
| `sequence_patterns_pca_pc2` | 2.16 ✅ |
| `ichimoku_pca_pc2` | 2.13 ✅ |
| `momentum_agg_range` | 1.95 ✅ |
| `returns_pca_pc2` | 1.93 ✅ |
| `time_pca_pc1` | 1.80 ✅ |
| `swing_position_agg_range` | 1.76 ✅ |
| `sequence_patterns_agg_range` | 1.52 ✅ |
| `macd_extended_agg_range` | 1.28 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.02522, top_mi=0.1146, max_vif=7.22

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

![joint_returns_pca_pc2](plots/joint_returns_pca_pc2.png)

![joint_swing_position_pca_pc2](plots/joint_swing_position_pca_pc2.png)

![joint_time_pca_pc1](plots/joint_time_pca_pc1.png)
