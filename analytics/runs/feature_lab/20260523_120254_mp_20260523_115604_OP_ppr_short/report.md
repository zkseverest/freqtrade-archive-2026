# Feature Lab: mp_20260523_115604_OP_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `OP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum_agg_range` | 0.01907 | 0.0000 |
| 2 | `swing_position_pca_pc2` | 0.01850 | 0.0000 |
| 3 | `volume_pca_pc1` | 0.01234 | 0.0186 |
| 4 | `time_pca_pc2` | 0.01205 | 0.0180 |
| 5 | `momentum_agg_max` | 0.01003 | 0.0104 |
| 6 | `multi_timeframe_agg_min` | 0.00764 | 0.0175 |
| 7 | `time_pca_pc1` | 0.00743 | 0.0000 |
| 8 | `swing_position_agg_mean` | 0.00599 | 0.0083 |
| 9 | `volatility_pca_pc2` | 0.00587 | 0.0928 |
| 10 | `multi_timeframe_pca_pc2` | 0.00556 | 0.0340 |
| 11 | `microstructure_agg_range` | 0.00555 | 0.0000 |
| 12 | `time_agg_range` | 0.00543 | 0.0000 |
| 13 | `returns_pca_pc2` | 0.00496 | 0.1009 |
| 14 | `macd_extended_agg_range` | 0.00466 | 0.0274 |
| 15 | `volatility_agg_max` | 0.00457 | 0.0481 |
| 16 | `time_agg_min` | 0.00398 | 0.0465 |
| 17 | `ichimoku_agg_min` | 0.00384 | 0.0000 |
| 18 | `multi_timeframe_agg_mean` | 0.00353 | 0.0000 |
| 19 | `swing_position_agg_range` | 0.00338 | 0.0000 |
| 20 | `regime_pca_pc1` | 0.00252 | 0.0000 |
| 21 | `regime_agg_max` | 0.00252 | 0.0000 |
| 22 | `multi_timeframe_agg_max` | 0.00218 | 0.0000 |
| 23 | `multi_timeframe_pca_pc1` | 0.00191 | 0.0000 |
| 24 | `macd_extended_pca_pc1` | 0.00183 | 0.0000 |
| 25 | `ichimoku_agg_max` | 0.00149 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_max` | 9.29 ⚠️ |
| `multi_timeframe_agg_mean` | 7.85 ⚠️ |
| `swing_position_pca_pc2` | 7.81 ⚠️ |
| `multi_timeframe_pca_pc1` | 7.35 ⚠️ |
| `regime_pca_pc1` | 6.45 ⚠️ |
| `swing_position_agg_mean` | 6.41 ⚠️ |
| `volatility_pca_pc2` | 5.40 ⚠️ |
| `swing_position_agg_range` | 5.11 ⚠️ |
| `ichimoku_agg_min` | 4.93 ✅ |
| `regime_agg_max` | 4.61 ✅ |
| `momentum_agg_max` | 4.49 ✅ |
| `multi_timeframe_agg_min` | 4.23 ✅ |
| `volatility_agg_max` | 4.02 ✅ |
| `multi_timeframe_pca_pc2` | 3.80 ✅ |
| `momentum_agg_range` | 3.46 ✅ |
| `ichimoku_agg_max` | 3.44 ✅ |
| `time_agg_range` | 2.57 ✅ |
| `time_pca_pc2` | 2.36 ✅ |
| `time_pca_pc1` | 2.05 ✅ |
| `macd_extended_agg_range` | 1.96 ✅ |
| `macd_extended_pca_pc1` | 1.87 ✅ |
| `returns_pca_pc2` | 1.84 ✅ |
| `volume_pca_pc1` | 1.62 ✅ |
| `microstructure_agg_range` | 1.46 ✅ |
| `time_agg_min` | 1.39 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.01907, top_mi=0.1009, max_vif=9.29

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

![joint_momentum_agg_range](plots/joint_momentum_agg_range.png)

![joint_swing_position_pca_pc2](plots/joint_swing_position_pca_pc2.png)

![joint_volume_pca_pc1](plots/joint_volume_pca_pc1.png)
