# Feature Lab: mp_20260523_115604_XLM_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XLM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe_pca_pc1` | 0.02153 | 0.0612 |
| 2 | `volume_pca_pc2` | 0.01170 | 0.0089 |
| 3 | `swing_position_agg_range` | 0.00973 | 0.0104 |
| 4 | `regime_agg_min` | 0.00644 | 0.0335 |
| 5 | `trend_agg_max` | 0.00477 | 0.0057 |
| 6 | `multi_timeframe_agg_mean` | 0.00468 | 0.0372 |
| 7 | `swing_position_agg_mean` | 0.00422 | 0.0131 |
| 8 | `volatility_agg_std` | 0.00320 | 0.0050 |
| 9 | `ichimoku_agg_min` | 0.00170 | 0.0127 |
| 10 | `volatility_pca_pc2` | 0.00123 | 0.0000 |
| 11 | `returns_agg_std` | 0.00112 | 0.0089 |
| 12 | `time_agg_min` | 0.00089 | 0.0258 |
| 13 | `regime_agg_max` | 0.00084 | 0.0108 |
| 14 | `volatility_agg_min` | 0.00059 | 0.0201 |
| 15 | `ichimoku_agg_max` | 0.00051 | 0.0033 |
| 16 | `swing_position_agg_min` | 0.00042 | 0.0014 |
| 17 | `macd_extended_pca_pc1` | 0.00039 | 0.0003 |
| 18 | `macd_extended_agg_min` | 0.00032 | 0.0023 |
| 19 | `sequence_patterns_agg_min` | 0.00012 | 0.0001 |
| 20 | `volume_pca_pc1` | 0.00012 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility_pca_pc2` | 6.38 ⚠️ |
| `multi_timeframe_agg_mean` | 5.03 ⚠️ |
| `swing_position_agg_mean` | 4.71 ✅ |
| `swing_position_agg_min` | 4.12 ✅ |
| `volume_pca_pc2` | 4.03 ✅ |
| `swing_position_agg_range` | 3.75 ✅ |
| `macd_extended_agg_min` | 3.33 ✅ |
| `multi_timeframe_pca_pc1` | 3.05 ✅ |
| `ichimoku_agg_max` | 2.87 ✅ |
| `ichimoku_agg_min` | 2.83 ✅ |
| `volatility_agg_std` | 2.79 ✅ |
| `returns_agg_std` | 2.55 ✅ |
| `trend_agg_max` | 2.28 ✅ |
| `volatility_agg_min` | 2.22 ✅ |
| `regime_agg_max` | 1.98 ✅ |
| `sequence_patterns_agg_min` | 1.79 ✅ |
| `volume_pca_pc1` | 1.56 ✅ |
| `regime_agg_min` | 1.45 ✅ |
| `macd_extended_pca_pc1` | 1.40 ✅ |
| `time_agg_min` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02153, top_mi=0.0612, max_vif=6.38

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

![joint_swing_position_agg_range](plots/joint_swing_position_agg_range.png)

![joint_volume_pca_pc2](plots/joint_volume_pca_pc2.png)
