# Feature Lab: mp_20260523_115604_DASH_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DASH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns_pca_pc2` | 0.03494 | 0.0537 |
| 2 | `sequence_patterns_pca_pc2` | 0.03465 | 0.0000 |
| 3 | `volatility_pca_pc2` | 0.01151 | 0.0000 |
| 4 | `macd_extended_agg_range` | 0.01150 | 0.0000 |
| 5 | `momentum_agg_max` | 0.01106 | 0.0000 |
| 6 | `multi_timeframe_agg_mean` | 0.00933 | 0.0108 |
| 7 | `volume_pca_pc2` | 0.00661 | 0.0430 |
| 8 | `returns_agg_min` | 0.00601 | 0.0000 |
| 9 | `time_pca_pc2` | 0.00551 | 0.0190 |
| 10 | `multi_timeframe_pca_pc1` | 0.00519 | 0.0527 |
| 11 | `regime_agg_std` | 0.00519 | 0.0237 |
| 12 | `time_agg_range` | 0.00474 | 0.0346 |
| 13 | `sequence_patterns_agg_range` | 0.00451 | 0.0267 |
| 14 | `macd_extended_pca_pc1` | 0.00430 | 0.0270 |
| 15 | `multi_timeframe_pca_pc2` | 0.00380 | 0.0183 |
| 16 | `trend_agg_min` | 0.00279 | 0.0000 |
| 17 | `returns_pca_pc1` | 0.00183 | 0.0000 |
| 18 | `multi_timeframe_agg_range` | 0.00109 | 0.0000 |
| 19 | `volume_agg_max` | 0.00051 | 0.0000 |
| 20 | `returns_agg_max` | 0.00050 | 0.0205 |
| 21 | `microstructure_agg_min` | 0.00038 | 0.0000 |
| 22 | `trend_agg_range` | 0.00016 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility_pca_pc2` | 8.27 ⚠️ |
| `multi_timeframe_agg_range` | 7.82 ⚠️ |
| `multi_timeframe_pca_pc2` | 7.67 ⚠️ |
| `returns_pca_pc1` | 7.56 ⚠️ |
| `returns_agg_max` | 5.72 ⚠️ |
| `returns_agg_min` | 5.10 ⚠️ |
| `multi_timeframe_agg_mean` | 5.03 ⚠️ |
| `multi_timeframe_pca_pc1` | 4.56 ✅ |
| `volume_agg_max` | 4.51 ✅ |
| `volume_pca_pc2` | 3.59 ✅ |
| `microstructure_agg_min` | 3.43 ✅ |
| `momentum_agg_max` | 3.07 ✅ |
| `trend_agg_min` | 2.87 ✅ |
| `returns_pca_pc2` | 2.21 ✅ |
| `trend_agg_range` | 2.14 ✅ |
| `sequence_patterns_pca_pc2` | 2.09 ✅ |
| `macd_extended_pca_pc1` | 2.05 ✅ |
| `regime_agg_std` | 1.82 ✅ |
| `macd_extended_agg_range` | 1.65 ✅ |
| `time_pca_pc2` | 1.64 ✅ |
| `time_agg_range` | 1.57 ✅ |
| `sequence_patterns_agg_range` | 1.43 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.03494, top_mi=0.0537, max_vif=8.27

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

![joint_returns_pca_pc2](plots/joint_returns_pca_pc2.png)

![joint_sequence_patterns_pca_pc2](plots/joint_sequence_patterns_pca_pc2.png)

![joint_volatility_pca_pc2](plots/joint_volatility_pca_pc2.png)
