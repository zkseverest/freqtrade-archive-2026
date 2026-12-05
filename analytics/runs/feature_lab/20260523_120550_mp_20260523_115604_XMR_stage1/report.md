# Feature Lab: mp_20260523_115604_XMR_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **68**
- After MI top-N: **68**
- After permutation importance: **12**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_agg_range` | 0.01018 | 0.0372 |
| 2 | `ichimoku_agg_min` | 0.00816 | 0.0062 |
| 3 | `volume_agg_min` | 0.00495 | 0.0417 |
| 4 | `volatility_agg_range` | 0.00359 | 0.0034 |
| 5 | `multi_timeframe_agg_max` | 0.00309 | 0.4020 |
| 6 | `regime_agg_mean` | 0.00304 | 0.0018 |
| 7 | `sequence_patterns_agg_std` | 0.00260 | 0.0000 |
| 8 | `time_agg_min` | 0.00217 | 0.0119 |
| 9 | `microstructure_agg_min` | 0.00134 | 0.0045 |
| 10 | `trend_pca_pc2` | 0.00101 | 0.0085 |
| 11 | `time_pca_pc1` | 0.00094 | 0.0040 |
| 12 | `returns_pca_pc2` | 0.00040 | 0.0012 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_agg_min` | 2.58 ✅ |
| `multi_timeframe_agg_max` | 2.45 ✅ |
| `volatility_agg_range` | 1.77 ✅ |
| `microstructure_agg_min` | 1.73 ✅ |
| `trend_pca_pc2` | 1.64 ✅ |
| `regime_agg_mean` | 1.46 ✅ |
| `time_pca_pc1` | 1.40 ✅ |
| `time_agg_range` | 1.31 ✅ |
| `sequence_patterns_agg_std` | 1.25 ✅ |
| `returns_pca_pc2` | 1.20 ✅ |
| `time_agg_min` | 1.12 ✅ |
| `volume_agg_min` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=12, top_perm=0.01018, top_mi=0.4020, max_vif=2.58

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

![joint_ichimoku_agg_min](plots/joint_ichimoku_agg_min.png)

![joint_time_agg_range](plots/joint_time_agg_range.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
