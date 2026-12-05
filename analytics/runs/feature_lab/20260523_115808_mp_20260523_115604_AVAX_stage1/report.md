# Feature Lab: mp_20260523_115604_AVAX_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AVAX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_agg_min` | 0.03014 | 0.0501 |
| 2 | `time_agg_range` | 0.00846 | 0.0048 |
| 3 | `trend_agg_range` | 0.00635 | 0.0075 |
| 4 | `regime_pca_pc1` | 0.00455 | 0.0089 |
| 5 | `trend_agg_min` | 0.00381 | 0.0085 |
| 6 | `regime_agg_min` | 0.00359 | 0.0141 |
| 7 | `multi_timeframe_agg_mean` | 0.00213 | 0.0379 |
| 8 | `volume_agg_max` | 0.00186 | 0.0014 |
| 9 | `volume_pca_pc2` | 0.00184 | 0.0097 |
| 10 | `microstructure_agg_range` | 0.00154 | 0.0009 |
| 11 | `momentum_agg_max` | 0.00152 | 0.0114 |
| 12 | `returns_agg_std` | 0.00147 | 0.0016 |
| 13 | `macd_extended_pca_pc1` | 0.00132 | 0.0000 |
| 14 | `volatility_agg_range` | 0.00119 | 0.0126 |
| 15 | `macd_extended_pca_pc2` | 0.00090 | 0.0062 |
| 16 | `sequence_patterns_pca_pc2` | 0.00052 | 0.0000 |
| 17 | `regime_agg_mean` | 0.00048 | 0.0099 |
| 18 | `returns_agg_range` | 0.00031 | 0.0000 |
| 19 | `volume_pca_pc1` | 0.00008 | 0.0000 |
| 20 | `ichimoku_agg_min` | 0.00000 | 0.0110 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_pca_pc1` | 7.16 ⚠️ |
| `returns_agg_std` | 6.79 ⚠️ |
| `returns_agg_range` | 6.37 ⚠️ |
| `volume_pca_pc2` | 3.99 ✅ |
| `regime_agg_mean` | 3.79 ✅ |
| `trend_agg_range` | 3.40 ✅ |
| `macd_extended_pca_pc2` | 3.33 ✅ |
| `ichimoku_agg_min` | 2.45 ✅ |
| `momentum_agg_max` | 2.41 ✅ |
| `trend_agg_min` | 2.30 ✅ |
| `volatility_agg_range` | 2.08 ✅ |
| `multi_timeframe_agg_mean` | 1.95 ✅ |
| `microstructure_agg_range` | 1.70 ✅ |
| `macd_extended_pca_pc1` | 1.62 ✅ |
| `volume_pca_pc1` | 1.52 ✅ |
| `volume_agg_max` | 1.47 ✅ |
| `sequence_patterns_pca_pc2` | 1.41 ✅ |
| `regime_agg_min` | 1.32 ✅ |
| `volume_agg_min` | 1.18 ✅ |
| `time_agg_range` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03014, top_mi=0.0501, max_vif=7.16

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

![joint_time_agg_range](plots/joint_time_agg_range.png)

![joint_trend_agg_range](plots/joint_trend_agg_range.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
