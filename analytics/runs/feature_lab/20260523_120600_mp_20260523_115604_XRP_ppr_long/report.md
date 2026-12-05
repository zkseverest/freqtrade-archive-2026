# Feature Lab: mp_20260523_115604_XRP_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XRP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **16**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_pca_pc2` | 0.05505 | 0.0177 |
| 2 | `swing_position_agg_max` | 0.01459 | 0.0619 |
| 3 | `volume_agg_min` | 0.00941 | 0.0000 |
| 4 | `returns_agg_max` | 0.00729 | 0.0000 |
| 5 | `sequence_patterns_pca_pc1` | 0.00497 | 0.0254 |
| 6 | `multi_timeframe_agg_range` | 0.00465 | 0.0000 |
| 7 | `volatility_agg_min` | 0.00434 | 0.0044 |
| 8 | `sequence_patterns_agg_min` | 0.00331 | 0.0651 |
| 9 | `time_pca_pc1` | 0.00259 | 0.0000 |
| 10 | `multi_timeframe_agg_min` | 0.00204 | 0.0000 |
| 11 | `returns_pca_pc1` | 0.00164 | 0.0314 |
| 12 | `regime_agg_range` | 0.00163 | 0.0000 |
| 13 | `ichimoku_pca_pc2` | 0.00153 | 0.0000 |
| 14 | `volatility_agg_max` | 0.00099 | 0.0000 |
| 15 | `trend_agg_min` | 0.00097 | 0.0178 |
| 16 | `returns_agg_min` | 0.00031 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_pca_pc1` | 6.11 ⚠️ |
| `returns_agg_max` | 5.63 ⚠️ |
| `sequence_patterns_pca_pc1` | 5.22 ⚠️ |
| `returns_agg_min` | 5.10 ⚠️ |
| `sequence_patterns_agg_min` | 4.13 ✅ |
| `multi_timeframe_agg_range` | 3.42 ✅ |
| `trend_agg_min` | 2.04 ✅ |
| `volatility_agg_max` | 1.75 ✅ |
| `multi_timeframe_agg_min` | 1.64 ✅ |
| `regime_agg_range` | 1.63 ✅ |
| `volatility_agg_min` | 1.54 ✅ |
| `ichimoku_pca_pc2` | 1.42 ✅ |
| `swing_position_agg_max` | 1.24 ✅ |
| `time_pca_pc1` | 1.14 ✅ |
| `volume_agg_min` | 1.10 ✅ |
| `time_pca_pc2` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=16, top_perm=0.05505, top_mi=0.0651, max_vif=6.11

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

![joint_swing_position_agg_max](plots/joint_swing_position_agg_max.png)

![joint_time_pca_pc2](plots/joint_time_pca_pc2.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
