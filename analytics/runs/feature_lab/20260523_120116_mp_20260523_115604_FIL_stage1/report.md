# Feature Lab: mp_20260523_115604_FIL_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `FIL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **26**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_agg_min` | 0.00800 | 0.0165 |
| 2 | `multi_timeframe_pca_pc1` | 0.00769 | 0.0712 |
| 3 | `swing_position_agg_mean` | 0.00728 | 0.0000 |
| 4 | `volume_pca_pc2` | 0.00640 | 0.0000 |
| 5 | `volume_agg_min` | 0.00605 | 0.1024 |
| 6 | `time_agg_range` | 0.00454 | 0.0412 |
| 7 | `swing_position_agg_min` | 0.00436 | 0.0331 |
| 8 | `momentum_agg_max` | 0.00342 | 0.0166 |
| 9 | `multi_timeframe_agg_min` | 0.00336 | 0.1230 |
| 10 | `time_pca_pc1` | 0.00327 | 0.0023 |
| 11 | `regime_pca_pc2` | 0.00301 | 0.0196 |
| 12 | `multi_timeframe_pca_pc2` | 0.00277 | 0.0237 |
| 13 | `ichimoku_agg_range` | 0.00173 | 0.0002 |
| 14 | `sequence_patterns_pca_pc2` | 0.00148 | 0.0027 |
| 15 | `sequence_patterns_agg_mean` | 0.00134 | 0.0000 |
| 16 | `swing_position_pca_pc2` | 0.00134 | 0.0026 |
| 17 | `volume_agg_max` | 0.00131 | 0.0000 |
| 18 | `macd_extended_pca_pc1` | 0.00129 | 0.0114 |
| 19 | `multi_timeframe_agg_mean` | 0.00111 | 0.0441 |
| 20 | `volatility_agg_min` | 0.00109 | 0.0299 |
| 21 | `macd_extended_agg_min` | 0.00095 | 0.0094 |
| 22 | `ichimoku_agg_max` | 0.00082 | 0.0000 |
| 23 | `sequence_patterns_agg_min` | 0.00065 | 0.0082 |
| 24 | `returns_agg_min` | 0.00060 | 0.0248 |
| 25 | `volume_pca_pc1` | 0.00028 | 0.0000 |
| 26 | `returns_agg_std` | 0.00014 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_min` | 9.11 ⚠️ |
| `ichimoku_agg_max` | 6.86 ⚠️ |
| `volume_pca_pc2` | 6.08 ⚠️ |
| `multi_timeframe_pca_pc1` | 5.59 ⚠️ |
| `swing_position_pca_pc2` | 5.20 ⚠️ |
| `volume_agg_max` | 4.61 ✅ |
| `ichimoku_agg_range` | 4.34 ✅ |
| `momentum_agg_max` | 4.16 ✅ |
| `swing_position_agg_min` | 4.07 ✅ |
| `macd_extended_agg_min` | 3.84 ✅ |
| `returns_agg_std` | 2.98 ✅ |
| `multi_timeframe_agg_min` | 2.95 ✅ |
| `multi_timeframe_agg_mean` | 2.94 ✅ |
| `regime_pca_pc2` | 2.69 ✅ |
| `multi_timeframe_pca_pc2` | 2.31 ✅ |
| `swing_position_agg_mean` | 2.27 ✅ |
| `volatility_agg_min` | 2.17 ✅ |
| `sequence_patterns_agg_min` | 1.93 ✅ |
| `volume_pca_pc1` | 1.77 ✅ |
| `sequence_patterns_pca_pc2` | 1.67 ✅ |
| `time_pca_pc1` | 1.50 ✅ |
| `time_agg_range` | 1.38 ✅ |
| `macd_extended_pca_pc1` | 1.35 ✅ |
| `sequence_patterns_agg_mean` | 1.35 ✅ |
| `volume_agg_min` | 1.21 ✅ |
| `time_agg_min` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.00800, top_mi=0.1230, max_vif=9.11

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

![joint_multi_timeframe_pca_pc1](plots/joint_multi_timeframe_pca_pc1.png)

![joint_swing_position_agg_mean](plots/joint_swing_position_agg_mean.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
