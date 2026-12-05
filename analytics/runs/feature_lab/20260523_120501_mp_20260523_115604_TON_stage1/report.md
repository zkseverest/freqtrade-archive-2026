# Feature Lab: mp_20260523_115604_TON_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TON/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_agg_min` | 0.01832 | 0.0084 |
| 2 | `swing_position_agg_range` | 0.01008 | 0.0204 |
| 3 | `multi_timeframe_agg_mean` | 0.00956 | 0.0377 |
| 4 | `macd_extended_agg_min` | 0.00656 | 0.0056 |
| 5 | `ichimoku_agg_min` | 0.00440 | 0.0200 |
| 6 | `trend_agg_min` | 0.00388 | 0.0000 |
| 7 | `multi_timeframe_pca_pc1` | 0.00375 | 0.1397 |
| 8 | `trend_agg_range` | 0.00339 | 0.0286 |
| 9 | `microstructure_agg_min` | 0.00299 | 0.0159 |
| 10 | `swing_position_agg_min` | 0.00248 | 0.0167 |
| 11 | `volume_pca_pc2` | 0.00215 | 0.0080 |
| 12 | `returns_pca_pc1` | 0.00114 | 0.0000 |
| 13 | `volume_pca_pc1` | 0.00110 | 0.0133 |
| 14 | `sequence_patterns_agg_mean` | 0.00104 | 0.0000 |
| 15 | `microstructure_agg_max` | 0.00102 | 0.0054 |
| 16 | `sequence_patterns_agg_min` | 0.00100 | 0.0106 |
| 17 | `ichimoku_agg_range` | 0.00044 | 0.0174 |
| 18 | `time_pca_pc2` | 0.00031 | 0.0000 |
| 19 | `returns_agg_min` | 0.00031 | 0.0022 |
| 20 | `volume_agg_max` | 0.00020 | 0.0126 |
| 21 | `regime_pca_pc1` | 0.00018 | 0.0083 |
| 22 | `returns_pca_pc2` | 0.00013 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_agg_min` | 6.32 ⚠️ |
| `returns_pca_pc1` | 6.08 ⚠️ |
| `regime_pca_pc1` | 5.93 ⚠️ |
| `returns_agg_min` | 5.50 ⚠️ |
| `macd_extended_agg_min` | 4.10 ✅ |
| `ichimoku_agg_range` | 3.83 ✅ |
| `volume_pca_pc2` | 3.62 ✅ |
| `swing_position_agg_min` | 3.43 ✅ |
| `trend_agg_range` | 3.01 ✅ |
| `multi_timeframe_pca_pc1` | 2.94 ✅ |
| `multi_timeframe_agg_mean` | 2.63 ✅ |
| `microstructure_agg_min` | 2.10 ✅ |
| `trend_agg_min` | 2.04 ✅ |
| `sequence_patterns_agg_min` | 1.91 ✅ |
| `swing_position_agg_range` | 1.72 ✅ |
| `regime_agg_min` | 1.62 ✅ |
| `returns_pca_pc2` | 1.60 ✅ |
| `microstructure_agg_max` | 1.57 ✅ |
| `sequence_patterns_agg_mean` | 1.36 ✅ |
| `volume_pca_pc1` | 1.27 ✅ |
| `volume_agg_max` | 1.25 ✅ |
| `time_pca_pc2` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.01832, top_mi=0.1397, max_vif=6.32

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

![joint_multi_timeframe_agg_mean](plots/joint_multi_timeframe_agg_mean.png)

![joint_regime_agg_min](plots/joint_regime_agg_min.png)

![joint_swing_position_agg_range](plots/joint_swing_position_agg_range.png)
