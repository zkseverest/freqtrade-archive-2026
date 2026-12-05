# Feature Lab: mp_20260523_115604_ATOM_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ATOM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **26**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum_agg_max` | 0.01224 | 0.0039 |
| 2 | `time_agg_min` | 0.00645 | 0.0058 |
| 3 | `swing_position_agg_mean` | 0.00643 | 0.0000 |
| 4 | `regime_pca_pc2` | 0.00537 | 0.0000 |
| 5 | `volume_pca_pc2` | 0.00460 | 0.0116 |
| 6 | `macd_extended_pca_pc1` | 0.00378 | 0.0059 |
| 7 | `volatility_agg_mean` | 0.00365 | 0.0115 |
| 8 | `swing_position_agg_range` | 0.00354 | 0.0059 |
| 9 | `ichimoku_agg_min` | 0.00273 | 0.0166 |
| 10 | `microstructure_agg_max` | 0.00264 | 0.0150 |
| 11 | `swing_position_agg_min` | 0.00227 | 0.0245 |
| 12 | `trend_agg_range` | 0.00219 | 0.0074 |
| 13 | `returns_agg_std` | 0.00194 | 0.0000 |
| 14 | `volume_agg_min` | 0.00161 | 0.0357 |
| 15 | `multi_timeframe_agg_min` | 0.00143 | 0.1110 |
| 16 | `multi_timeframe_pca_pc2` | 0.00130 | 0.0054 |
| 17 | `ichimoku_agg_range` | 0.00128 | 0.0000 |
| 18 | `volume_pca_pc1` | 0.00122 | 0.0022 |
| 19 | `multi_timeframe_agg_std` | 0.00115 | 0.2969 |
| 20 | `macd_extended_agg_range` | 0.00111 | 0.0053 |
| 21 | `sequence_patterns_pca_pc1` | 0.00096 | 0.0036 |
| 22 | `microstructure_agg_min` | 0.00075 | 0.0062 |
| 23 | `volatility_agg_min` | 0.00074 | 0.0269 |
| 24 | `time_pca_pc1` | 0.00062 | 0.0080 |
| 25 | `returns_agg_range` | 0.00062 | 0.0000 |
| 26 | `sequence_patterns_pca_pc2` | 0.00058 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_agg_min` | 9.35 ⚠️ |
| `returns_agg_std` | 7.24 ⚠️ |
| `returns_agg_range` | 7.04 ⚠️ |
| `swing_position_agg_mean` | 6.09 ⚠️ |
| `ichimoku_agg_range` | 5.74 ⚠️ |
| `volatility_agg_mean` | 5.43 ⚠️ |
| `multi_timeframe_agg_std` | 5.02 ⚠️ |
| `swing_position_agg_min` | 4.70 ✅ |
| `volume_pca_pc2` | 4.56 ✅ |
| `swing_position_agg_range` | 4.52 ✅ |
| `momentum_agg_max` | 4.09 ✅ |
| `multi_timeframe_pca_pc2` | 3.74 ✅ |
| `regime_pca_pc2` | 3.67 ✅ |
| `sequence_patterns_pca_pc1` | 3.65 ✅ |
| `microstructure_agg_min` | 2.90 ✅ |
| `trend_agg_range` | 2.36 ✅ |
| `microstructure_agg_max` | 2.03 ✅ |
| `volatility_agg_min` | 2.02 ✅ |
| `multi_timeframe_agg_min` | 2.01 ✅ |
| `macd_extended_agg_range` | 1.75 ✅ |
| `volume_agg_min` | 1.72 ✅ |
| `volume_pca_pc1` | 1.65 ✅ |
| `macd_extended_pca_pc1` | 1.54 ✅ |
| `sequence_patterns_pca_pc2` | 1.49 ✅ |
| `time_pca_pc1` | 1.21 ✅ |
| `time_agg_min` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.01224, top_mi=0.2969, max_vif=9.35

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

![joint_momentum_agg_max](plots/joint_momentum_agg_max.png)

![joint_swing_position_agg_mean](plots/joint_swing_position_agg_mean.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
