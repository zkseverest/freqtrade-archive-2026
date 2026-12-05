# Feature Lab: mp_20260523_115604_NEAR_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `NEAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position_agg_mean` | 0.02309 | 0.0027 |
| 2 | `regime_agg_mean` | 0.01349 | 0.0733 |
| 3 | `time_agg_min` | 0.01068 | 0.0761 |
| 4 | `volume_pca_pc2` | 0.00719 | 0.0000 |
| 5 | `swing_position_agg_min` | 0.00704 | 0.0000 |
| 6 | `microstructure_pca_pc2` | 0.00652 | 0.0196 |
| 7 | `sequence_patterns_agg_range` | 0.00637 | 0.0341 |
| 8 | `macd_extended_agg_range` | 0.00488 | 0.0121 |
| 9 | `volatility_agg_mean` | 0.00483 | 0.0000 |
| 10 | `sequence_patterns_pca_pc2` | 0.00386 | 0.0411 |
| 11 | `swing_position_pca_pc2` | 0.00360 | 0.0247 |
| 12 | `sequence_patterns_pca_pc1` | 0.00318 | 0.0180 |
| 13 | `trend_agg_max` | 0.00236 | 0.0000 |
| 14 | `ichimoku_agg_range` | 0.00231 | 0.0000 |
| 15 | `returns_agg_std` | 0.00218 | 0.0425 |
| 16 | `swing_position_agg_range` | 0.00202 | 0.0056 |
| 17 | `macd_extended_agg_min` | 0.00179 | 0.0000 |
| 18 | `regime_pca_pc2` | 0.00093 | 0.0000 |
| 19 | `sequence_patterns_agg_min` | 0.00092 | 0.0035 |
| 20 | `multi_timeframe_pca_pc1` | 0.00091 | 0.0000 |
| 21 | `volume_pca_pc1` | 0.00049 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `sequence_patterns_pca_pc1` | 7.09 ⚠️ |
| `regime_pca_pc2` | 6.17 ⚠️ |
| `swing_position_agg_mean` | 5.14 ⚠️ |
| `swing_position_agg_min` | 5.04 ⚠️ |
| `sequence_patterns_agg_min` | 4.96 ✅ |
| `swing_position_pca_pc2` | 4.68 ✅ |
| `volume_pca_pc2` | 4.45 ✅ |
| `multi_timeframe_pca_pc1` | 4.21 ✅ |
| `swing_position_agg_range` | 4.08 ✅ |
| `microstructure_pca_pc2` | 3.57 ✅ |
| `macd_extended_agg_min` | 3.28 ✅ |
| `volatility_agg_mean` | 3.16 ✅ |
| `trend_agg_max` | 2.49 ✅ |
| `sequence_patterns_pca_pc2` | 2.22 ✅ |
| `regime_agg_mean` | 2.01 ✅ |
| `returns_agg_std` | 1.99 ✅ |
| `ichimoku_agg_range` | 1.97 ✅ |
| `macd_extended_agg_range` | 1.53 ✅ |
| `sequence_patterns_agg_range` | 1.51 ✅ |
| `volume_pca_pc1` | 1.24 ✅ |
| `time_agg_min` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.02309, top_mi=0.0761, max_vif=7.09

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

![joint_regime_agg_mean](plots/joint_regime_agg_mean.png)

![joint_swing_position_agg_mean](plots/joint_swing_position_agg_mean.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
