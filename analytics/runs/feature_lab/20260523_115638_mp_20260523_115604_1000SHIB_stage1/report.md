# Feature Lab: mp_20260523_115604_1000SHIB_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe_pca_pc2` | 0.01331 | 0.0273 |
| 2 | `momentum_agg_range` | 0.00759 | 0.0067 |
| 3 | `regime_pca_pc2` | 0.00708 | 0.0221 |
| 4 | `trend_pca_pc2` | 0.00615 | 0.0038 |
| 5 | `volume_agg_max` | 0.00495 | 0.0092 |
| 6 | `time_agg_min` | 0.00472 | 0.0113 |
| 7 | `volatility_agg_std` | 0.00382 | 0.0037 |
| 8 | `ichimoku_agg_range` | 0.00347 | 0.0121 |
| 9 | `sequence_patterns_agg_min` | 0.00336 | 0.0138 |
| 10 | `regime_agg_min` | 0.00318 | 0.0239 |
| 11 | `volatility_agg_min` | 0.00281 | 0.0172 |
| 12 | `trend_agg_range` | 0.00271 | 0.0124 |
| 13 | `trend_agg_min` | 0.00222 | 0.0106 |
| 14 | `regime_agg_mean` | 0.00193 | 0.0000 |
| 15 | `momentum_agg_max` | 0.00127 | 0.0028 |
| 16 | `volume_agg_min` | 0.00076 | 0.0723 |
| 17 | `sequence_patterns_agg_mean` | 0.00053 | 0.0058 |
| 18 | `ichimoku_agg_min` | 0.00044 | 0.0067 |
| 19 | `multi_timeframe_pca_pc1` | 0.00030 | 0.0979 |
| 20 | `macd_extended_agg_range` | 0.00001 | 0.0013 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend_pca_pc2` | 8.08 ⚠️ |
| `trend_agg_range` | 7.25 ⚠️ |
| `ichimoku_agg_min` | 6.06 ⚠️ |
| `regime_pca_pc2` | 4.95 ✅ |
| `ichimoku_agg_range` | 3.26 ✅ |
| `momentum_agg_max` | 3.05 ✅ |
| `regime_agg_mean` | 2.85 ✅ |
| `volatility_agg_std` | 2.81 ✅ |
| `volume_agg_max` | 2.79 ✅ |
| `multi_timeframe_pca_pc1` | 2.70 ✅ |
| `momentum_agg_range` | 2.44 ✅ |
| `trend_agg_min` | 2.09 ✅ |
| `multi_timeframe_pca_pc2` | 1.96 ✅ |
| `sequence_patterns_agg_min` | 1.90 ✅ |
| `sequence_patterns_agg_mean` | 1.35 ✅ |
| `macd_extended_agg_range` | 1.35 ✅ |
| `volatility_agg_min` | 1.33 ✅ |
| `regime_agg_min` | 1.29 ✅ |
| `volume_agg_min` | 1.19 ✅ |
| `time_agg_min` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01331, top_mi=0.0979, max_vif=8.08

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

![joint_momentum_agg_range](plots/joint_momentum_agg_range.png)

![joint_multi_timeframe_pca_pc2](plots/joint_multi_timeframe_pca_pc2.png)

![joint_regime_pca_pc2](plots/joint_regime_pca_pc2.png)
