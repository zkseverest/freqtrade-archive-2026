# Feature Lab: mp_20260523_115604_OP_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `OP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_agg_max` | 0.01532 | 0.0178 |
| 2 | `multi_timeframe_agg_min` | 0.01358 | 0.1308 |
| 3 | `swing_position_agg_range` | 0.00679 | 0.0036 |
| 4 | `volume_pca_pc2` | 0.00598 | 0.0092 |
| 5 | `trend_agg_range` | 0.00595 | 0.0192 |
| 6 | `swing_position_agg_min` | 0.00524 | 0.0000 |
| 7 | `returns_pca_pc1` | 0.00291 | 0.0000 |
| 8 | `regime_agg_mean` | 0.00217 | 0.0156 |
| 9 | `time_pca_pc2` | 0.00206 | 0.0073 |
| 10 | `macd_extended_agg_range` | 0.00199 | 0.0025 |
| 11 | `swing_position_agg_mean` | 0.00139 | 0.0047 |
| 12 | `regime_pca_pc2` | 0.00122 | 0.0135 |
| 13 | `time_pca_pc1` | 0.00104 | 0.0108 |
| 14 | `sequence_patterns_agg_min` | 0.00100 | 0.0020 |
| 15 | `sequence_patterns_agg_std` | 0.00071 | 0.0019 |
| 16 | `sequence_patterns_agg_mean` | 0.00065 | 0.0016 |
| 17 | `ichimoku_agg_range` | 0.00051 | 0.0176 |
| 18 | `ichimoku_pca_pc1` | 0.00048 | 0.0053 |
| 19 | `microstructure_pca_pc1` | 0.00041 | 0.0086 |
| 20 | `macd_extended_pca_pc2` | 0.00033 | 0.0000 |
| 21 | `volume_agg_min` | 0.00028 | 0.0631 |
| 22 | `sequence_patterns_agg_range` | 0.00023 | 0.0011 |
| 23 | `macd_extended_agg_min` | 0.00003 | 0.0078 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_pca_pc1` | 8.52 ⚠️ |
| `regime_agg_mean` | 8.14 ⚠️ |
| `regime_agg_max` | 8.05 ⚠️ |
| `macd_extended_agg_min` | 4.75 ✅ |
| `sequence_patterns_agg_std` | 4.71 ✅ |
| `swing_position_agg_mean` | 4.29 ✅ |
| `returns_pca_pc1` | 4.21 ✅ |
| `regime_pca_pc2` | 4.11 ✅ |
| `macd_extended_pca_pc2` | 3.96 ✅ |
| `volume_pca_pc2` | 3.76 ✅ |
| `sequence_patterns_agg_range` | 3.64 ✅ |
| `swing_position_agg_range` | 3.64 ✅ |
| `swing_position_agg_min` | 3.55 ✅ |
| `sequence_patterns_agg_min` | 2.70 ✅ |
| `microstructure_pca_pc1` | 2.20 ✅ |
| `trend_agg_range` | 2.12 ✅ |
| `ichimoku_agg_range` | 2.10 ✅ |
| `sequence_patterns_agg_mean` | 1.74 ✅ |
| `multi_timeframe_agg_min` | 1.63 ✅ |
| `macd_extended_agg_range` | 1.56 ✅ |
| `volume_agg_min` | 1.10 ✅ |
| `time_pca_pc2` | 1.10 ✅ |
| `time_pca_pc1` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.01532, top_mi=0.1308, max_vif=8.52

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

![joint_multi_timeframe_agg_min](plots/joint_multi_timeframe_agg_min.png)

![joint_regime_agg_max](plots/joint_regime_agg_max.png)

![joint_swing_position_agg_range](plots/joint_swing_position_agg_range.png)
