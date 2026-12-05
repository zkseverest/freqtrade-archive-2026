# Feature Lab: mp_20260523_115604_IOTA_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `IOTA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `swing_position_agg_range` | 0.01769 | 0.0000 |
| 2 | `regime_agg_mean` | 0.01561 | 0.0881 |
| 3 | `ichimoku_agg_min` | 0.01462 | 0.0000 |
| 4 | `trend_agg_mean` | 0.01348 | 0.0171 |
| 5 | `volume_agg_max` | 0.01113 | 0.1075 |
| 6 | `volatility_agg_max` | 0.00978 | 0.0000 |
| 7 | `microstructure_pca_pc2` | 0.00931 | 0.0210 |
| 8 | `trend_agg_min` | 0.00740 | 0.0000 |
| 9 | `regime_agg_min` | 0.00694 | 0.0382 |
| 10 | `macd_extended_pca_pc1` | 0.00680 | 0.0000 |
| 11 | `sequence_patterns_pca_pc1` | 0.00668 | 0.0000 |
| 12 | `returns_agg_min` | 0.00535 | 0.0441 |
| 13 | `volume_agg_min` | 0.00505 | 0.0680 |
| 14 | `sequence_patterns_pca_pc2` | 0.00498 | 0.0429 |
| 15 | `microstructure_pca_pc1` | 0.00436 | 0.0000 |
| 16 | `time_agg_range` | 0.00424 | 0.0000 |
| 17 | `trend_agg_max` | 0.00267 | 0.0000 |
| 18 | `multi_timeframe_agg_min` | 0.00265 | 0.0405 |
| 19 | `microstructure_agg_min` | 0.00141 | 0.0244 |
| 20 | `regime_pca_pc2` | 0.00132 | 0.0000 |
| 21 | `volume_pca_pc2` | 0.00110 | 0.0059 |
| 22 | `time_agg_min` | 0.00072 | 0.0459 |
| 23 | `multi_timeframe_pca_pc1` | 0.00063 | 0.0124 |
| 24 | `returns_agg_max` | 0.00057 | 0.0000 |
| 25 | `multi_timeframe_agg_range` | 0.00030 | 0.0103 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend_agg_max` | 8.66 ⚠️ |
| `trend_agg_mean` | 8.23 ⚠️ |
| `microstructure_pca_pc1` | 7.57 ⚠️ |
| `microstructure_pca_pc2` | 7.25 ⚠️ |
| `volume_pca_pc2` | 7.12 ⚠️ |
| `multi_timeframe_pca_pc1` | 6.36 ⚠️ |
| `multi_timeframe_agg_range` | 5.61 ⚠️ |
| `returns_agg_min` | 5.40 ⚠️ |
| `returns_agg_max` | 5.27 ⚠️ |
| `regime_pca_pc2` | 4.54 ✅ |
| `volume_agg_max` | 3.87 ✅ |
| `microstructure_agg_min` | 3.50 ✅ |
| `multi_timeframe_agg_min` | 3.46 ✅ |
| `ichimoku_agg_min` | 3.45 ✅ |
| `sequence_patterns_pca_pc1` | 2.88 ✅ |
| `volatility_agg_max` | 2.64 ✅ |
| `trend_agg_min` | 2.61 ✅ |
| `sequence_patterns_pca_pc2` | 2.15 ✅ |
| `regime_agg_mean` | 2.13 ✅ |
| `macd_extended_pca_pc1` | 1.67 ✅ |
| `swing_position_agg_range` | 1.59 ✅ |
| `volume_agg_min` | 1.56 ✅ |
| `regime_agg_min` | 1.37 ✅ |
| `time_agg_range` | 1.17 ✅ |
| `time_agg_min` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.01769, top_mi=0.1075, max_vif=8.66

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

![joint_regime_agg_mean](plots/joint_regime_agg_mean.png)

![joint_swing_position_agg_range](plots/joint_swing_position_agg_range.png)
