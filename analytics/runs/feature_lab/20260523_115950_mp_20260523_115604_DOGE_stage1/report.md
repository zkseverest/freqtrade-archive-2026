# Feature Lab: mp_20260523_115604_DOGE_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOGE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe_pca_pc1` | 0.01400 | 0.0924 |
| 2 | `momentum_agg_max` | 0.01316 | 0.0055 |
| 3 | `trend_agg_min` | 0.00977 | 0.0074 |
| 4 | `microstructure_agg_range` | 0.00867 | 0.0077 |
| 5 | `ichimoku_agg_min` | 0.00586 | 0.0134 |
| 6 | `multi_timeframe_agg_mean` | 0.00520 | 0.0489 |
| 7 | `macd_extended_agg_range` | 0.00474 | 0.0156 |
| 8 | `time_agg_range` | 0.00361 | 0.0228 |
| 9 | `multi_timeframe_agg_range` | 0.00304 | 0.4337 |
| 10 | `regime_agg_min` | 0.00276 | 0.0360 |
| 11 | `volatility_pca_pc1` | 0.00222 | 0.0095 |
| 12 | `time_agg_min` | 0.00220 | 0.0161 |
| 13 | `returns_pca_pc2` | 0.00164 | 0.0052 |
| 14 | `volume_pca_pc2` | 0.00163 | 0.0170 |
| 15 | `sequence_patterns_agg_std` | 0.00127 | 0.0000 |
| 16 | `returns_pca_pc1` | 0.00125 | 0.0000 |
| 17 | `trend_agg_range` | 0.00114 | 0.0000 |
| 18 | `volume_agg_max` | 0.00103 | 0.0173 |
| 19 | `macd_extended_pca_pc2` | 0.00101 | 0.0043 |
| 20 | `multi_timeframe_agg_min` | 0.00076 | 0.1700 |
| 21 | `microstructure_pca_pc2` | 0.00070 | 0.0079 |
| 22 | `sequence_patterns_agg_range` | 0.00061 | 0.0059 |
| 23 | `macd_extended_pca_pc1` | 0.00032 | 0.0028 |
| 24 | `volume_pca_pc1` | 0.00015 | 0.0033 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_range` | 7.25 ⚠️ |
| `volume_pca_pc2` | 6.75 ⚠️ |
| `returns_pca_pc1` | 5.45 ⚠️ |
| `multi_timeframe_pca_pc1` | 4.59 ✅ |
| `volume_agg_max` | 4.54 ✅ |
| `multi_timeframe_agg_mean` | 3.97 ✅ |
| `macd_extended_pca_pc2` | 3.59 ✅ |
| `sequence_patterns_agg_std` | 3.40 ✅ |
| `ichimoku_agg_min` | 3.35 ✅ |
| `sequence_patterns_agg_range` | 3.24 ✅ |
| `momentum_agg_max` | 3.24 ✅ |
| `multi_timeframe_agg_min` | 3.07 ✅ |
| `macd_extended_pca_pc1` | 2.85 ✅ |
| `trend_agg_min` | 2.35 ✅ |
| `trend_agg_range` | 2.12 ✅ |
| `volatility_pca_pc1` | 1.97 ✅ |
| `microstructure_pca_pc2` | 1.88 ✅ |
| `macd_extended_agg_range` | 1.74 ✅ |
| `returns_pca_pc2` | 1.66 ✅ |
| `microstructure_agg_range` | 1.64 ✅ |
| `regime_agg_min` | 1.52 ✅ |
| `volume_pca_pc1` | 1.25 ✅ |
| `time_agg_range` | 1.08 ✅ |
| `time_agg_min` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.01400, top_mi=0.4337, max_vif=7.25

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

![joint_multi_timeframe_pca_pc1](plots/joint_multi_timeframe_pca_pc1.png)

![joint_trend_agg_min](plots/joint_trend_agg_min.png)
