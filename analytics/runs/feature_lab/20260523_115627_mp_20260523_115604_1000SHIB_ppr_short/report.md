# Feature Lab: mp_20260523_115604_1000SHIB_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position_agg_min` | 0.03508 | 0.0714 |
| 2 | `microstructure_pca_pc1` | 0.02387 | 0.0392 |
| 3 | `macd_extended_agg_max` | 0.01930 | 0.0091 |
| 4 | `momentum_agg_range` | 0.01815 | 0.0300 |
| 5 | `volatility_agg_min` | 0.01316 | 0.0000 |
| 6 | `microstructure_agg_mean` | 0.00996 | 0.0169 |
| 7 | `macd_extended_pca_pc1` | 0.00950 | 0.0378 |
| 8 | `sequence_patterns_agg_std` | 0.00882 | 0.0380 |
| 9 | `returns_agg_std` | 0.00869 | 0.0000 |
| 10 | `regime_pca_pc2` | 0.00570 | 0.0000 |
| 11 | `microstructure_agg_range` | 0.00478 | 0.0000 |
| 12 | `swing_position_agg_range` | 0.00431 | 0.0000 |
| 13 | `ichimoku_agg_range` | 0.00303 | 0.0991 |
| 14 | `macd_extended_agg_min` | 0.00259 | 0.0000 |
| 15 | `momentum_agg_max` | 0.00238 | 0.0074 |
| 16 | `regime_agg_max` | 0.00096 | 0.0074 |
| 17 | `time_pca_pc2` | 0.00072 | 0.0109 |
| 18 | `multi_timeframe_pca_pc2` | 0.00058 | 0.0000 |
| 19 | `multi_timeframe_agg_std` | 0.00057 | 0.0000 |
| 20 | `trend_agg_range` | 0.00052 | 0.0307 |
| 21 | `sequence_patterns_agg_min` | 0.00024 | 0.0000 |
| 22 | `sequence_patterns_pca_pc2` | 0.00008 | 0.0078 |
| 23 | `volume_agg_min` | 0.00004 | 0.0051 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure_pca_pc1` | 7.50 ⚠️ |
| `microstructure_agg_mean` | 6.24 ⚠️ |
| `momentum_agg_max` | 4.97 ✅ |
| `multi_timeframe_agg_std` | 4.61 ✅ |
| `regime_agg_max` | 4.52 ✅ |
| `regime_pca_pc2` | 4.51 ✅ |
| `macd_extended_agg_min` | 4.22 ✅ |
| `swing_position_agg_min` | 3.54 ✅ |
| `returns_agg_std` | 3.34 ✅ |
| `momentum_agg_range` | 3.20 ✅ |
| `sequence_patterns_agg_min` | 2.74 ✅ |
| `multi_timeframe_pca_pc2` | 2.65 ✅ |
| `trend_agg_range` | 2.30 ✅ |
| `macd_extended_pca_pc1` | 1.97 ✅ |
| `sequence_patterns_pca_pc2` | 1.96 ✅ |
| `volatility_agg_min` | 1.96 ✅ |
| `microstructure_agg_range` | 1.86 ✅ |
| `sequence_patterns_agg_std` | 1.73 ✅ |
| `swing_position_agg_range` | 1.65 ✅ |
| `ichimoku_agg_range` | 1.54 ✅ |
| `macd_extended_agg_max` | 1.53 ✅ |
| `time_pca_pc2` | 1.28 ✅ |
| `volume_agg_min` | 1.24 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.03508, top_mi=0.0991, max_vif=7.50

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

![joint_macd_extended_agg_max](plots/joint_macd_extended_agg_max.png)

![joint_microstructure_pca_pc1](plots/joint_microstructure_pca_pc1.png)

![joint_swing_position_agg_min](plots/joint_swing_position_agg_min.png)
