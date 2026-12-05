# Feature Lab: mp_20260523_115604_DOT_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOT/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `volume_pca_pc1` | 0.01382 | 0.0071 |
| 2 | `time_agg_min` | 0.01148 | 0.0189 |
| 3 | `microstructure_agg_mean` | 0.01065 | 0.0126 |
| 4 | `time_pca_pc1` | 0.01027 | 0.0214 |
| 5 | `volatility_agg_min` | 0.00942 | 0.0187 |
| 6 | `regime_pca_pc2` | 0.00887 | 0.0000 |
| 7 | `multi_timeframe_pca_pc2` | 0.00804 | 0.0563 |
| 8 | `ichimoku_pca_pc1` | 0.00706 | 0.0255 |
| 9 | `momentum_agg_min` | 0.00668 | 0.0000 |
| 10 | `sequence_patterns_pca_pc1` | 0.00630 | 0.0000 |
| 11 | `returns_pca_pc1` | 0.00538 | 0.0000 |
| 12 | `multi_timeframe_agg_mean` | 0.00453 | 0.0205 |
| 13 | `multi_timeframe_agg_max` | 0.00352 | 0.0407 |
| 14 | `multi_timeframe_pca_pc1` | 0.00311 | 0.1061 |
| 15 | `ichimoku_pca_pc2` | 0.00252 | 0.0552 |
| 16 | `regime_pca_pc1` | 0.00217 | 0.0422 |
| 17 | `ichimoku_agg_range` | 0.00116 | 0.0055 |
| 18 | `trend_agg_range` | 0.00109 | 0.0156 |
| 19 | `microstructure_agg_max` | 0.00037 | 0.0207 |
| 20 | `returns_agg_range` | 0.00030 | 0.0000 |
| 21 | `time_pca_pc2` | 0.00012 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_max` | 8.76 ⚠️ |
| `multi_timeframe_pca_pc1` | 8.31 ⚠️ |
| `regime_pca_pc2` | 7.95 ⚠️ |
| `ichimoku_pca_pc1` | 7.44 ⚠️ |
| `regime_pca_pc1` | 6.37 ⚠️ |
| `returns_pca_pc1` | 5.64 ⚠️ |
| `multi_timeframe_agg_mean` | 5.38 ⚠️ |
| `multi_timeframe_pca_pc2` | 4.82 ✅ |
| `microstructure_agg_mean` | 3.35 ✅ |
| `microstructure_agg_max` | 3.35 ✅ |
| `sequence_patterns_pca_pc1` | 2.73 ✅ |
| `ichimoku_agg_range` | 2.67 ✅ |
| `trend_agg_range` | 2.58 ✅ |
| `ichimoku_pca_pc2` | 2.24 ✅ |
| `momentum_agg_min` | 2.08 ✅ |
| `returns_agg_range` | 1.94 ✅ |
| `volume_pca_pc1` | 1.70 ✅ |
| `time_pca_pc1` | 1.29 ✅ |
| `time_pca_pc2` | 1.27 ✅ |
| `volatility_agg_min` | 1.27 ✅ |
| `time_agg_min` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01382, top_mi=0.1061, max_vif=8.76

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

![joint_microstructure_agg_mean](plots/joint_microstructure_agg_mean.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)

![joint_volume_pca_pc1](plots/joint_volume_pca_pc1.png)
