# Feature Lab: mp_20260523_115604_AVAX_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AVAX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `macd_extended_agg_range` | 0.02343 | 0.0233 |
| 2 | `volatility_agg_max` | 0.00963 | 0.0214 |
| 3 | `macd_extended_agg_min` | 0.00892 | 0.0564 |
| 4 | `microstructure_agg_mean` | 0.00742 | 0.0557 |
| 5 | `regime_pca_pc2` | 0.00647 | 0.0224 |
| 6 | `volatility_pca_pc2` | 0.00628 | 0.0000 |
| 7 | `volume_agg_max` | 0.00528 | 0.0454 |
| 8 | `sequence_patterns_agg_std` | 0.00498 | 0.0118 |
| 9 | `multi_timeframe_pca_pc2` | 0.00448 | 0.0000 |
| 10 | `sequence_patterns_agg_mean` | 0.00430 | 0.0000 |
| 11 | `time_agg_min` | 0.00288 | 0.0012 |
| 12 | `ichimoku_agg_min` | 0.00271 | 0.0000 |
| 13 | `sequence_patterns_pca_pc2` | 0.00248 | 0.0040 |
| 14 | `regime_agg_mean` | 0.00138 | 0.0000 |
| 15 | `multi_timeframe_agg_min` | 0.00121 | 0.0354 |
| 16 | `time_agg_range` | 0.00110 | 0.0443 |
| 17 | `regime_agg_range` | 0.00091 | 0.0000 |
| 18 | `returns_agg_min` | 0.00079 | 0.0150 |
| 19 | `volume_agg_min` | 0.00076 | 0.0000 |
| 20 | `trend_agg_min` | 0.00032 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_agg_range` | 9.50 ⚠️ |
| `regime_agg_mean` | 8.97 ⚠️ |
| `volatility_pca_pc2` | 8.13 ⚠️ |
| `returns_agg_min` | 5.64 ⚠️ |
| `regime_pca_pc2` | 4.35 ✅ |
| `volume_agg_max` | 3.82 ✅ |
| `ichimoku_agg_min` | 3.41 ✅ |
| `volatility_agg_max` | 3.36 ✅ |
| `macd_extended_agg_min` | 3.12 ✅ |
| `multi_timeframe_pca_pc2` | 2.96 ✅ |
| `trend_agg_min` | 2.65 ✅ |
| `microstructure_agg_mean` | 2.54 ✅ |
| `sequence_patterns_agg_mean` | 2.26 ✅ |
| `multi_timeframe_agg_min` | 2.01 ✅ |
| `sequence_patterns_pca_pc2` | 1.87 ✅ |
| `volume_agg_min` | 1.78 ✅ |
| `macd_extended_agg_range` | 1.53 ✅ |
| `sequence_patterns_agg_std` | 1.37 ✅ |
| `time_agg_min` | 1.15 ✅ |
| `time_agg_range` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02343, top_mi=0.0564, max_vif=9.50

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

![joint_macd_extended_agg_min](plots/joint_macd_extended_agg_min.png)

![joint_macd_extended_agg_range](plots/joint_macd_extended_agg_range.png)

![joint_volatility_agg_max](plots/joint_volatility_agg_max.png)
