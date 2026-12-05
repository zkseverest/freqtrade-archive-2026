# Feature Lab: mp_20260523_115604_POL_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `POL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `trend_agg_range` | 0.01812 | 0.0000 |
| 2 | `volume_agg_min` | 0.01029 | 0.0297 |
| 3 | `trend_agg_min` | 0.00934 | 0.0209 |
| 4 | `macd_extended_pca_pc2` | 0.00591 | 0.0439 |
| 5 | `ichimoku_agg_max` | 0.00571 | 0.0568 |
| 6 | `macd_extended_agg_range` | 0.00494 | 0.0207 |
| 7 | `multi_timeframe_agg_range` | 0.00492 | 0.0442 |
| 8 | `sequence_patterns_pca_pc1` | 0.00450 | 0.0000 |
| 9 | `swing_position_agg_mean` | 0.00437 | 0.0292 |
| 10 | `microstructure_pca_pc1` | 0.00358 | 0.0000 |
| 11 | `volume_pca_pc1` | 0.00354 | 0.0172 |
| 12 | `volatility_agg_min` | 0.00344 | 0.0114 |
| 13 | `momentum_agg_range` | 0.00247 | 0.0000 |
| 14 | `ichimoku_agg_range` | 0.00246 | 0.0171 |
| 15 | `regime_agg_mean` | 0.00146 | 0.0085 |
| 16 | `returns_agg_max` | 0.00136 | 0.0000 |
| 17 | `volume_pca_pc2` | 0.00118 | 0.0000 |
| 18 | `multi_timeframe_agg_min` | 0.00032 | 0.0250 |
| 19 | `swing_position_pca_pc2` | 0.00014 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_agg_max` | 7.20 ⚠️ |
| `multi_timeframe_agg_range` | 5.94 ⚠️ |
| `returns_agg_max` | 4.54 ✅ |
| `volume_pca_pc2` | 3.74 ✅ |
| `microstructure_pca_pc1` | 3.62 ✅ |
| `swing_position_pca_pc2` | 3.47 ✅ |
| `ichimoku_agg_range` | 3.35 ✅ |
| `macd_extended_pca_pc2` | 2.37 ✅ |
| `sequence_patterns_pca_pc1` | 2.30 ✅ |
| `regime_agg_mean` | 2.19 ✅ |
| `trend_agg_min` | 2.12 ✅ |
| `trend_agg_range` | 2.01 ✅ |
| `multi_timeframe_agg_min` | 2.01 ✅ |
| `momentum_agg_range` | 1.90 ✅ |
| `macd_extended_agg_range` | 1.70 ✅ |
| `swing_position_agg_mean` | 1.53 ✅ |
| `volume_pca_pc1` | 1.47 ✅ |
| `volatility_agg_min` | 1.29 ✅ |
| `volume_agg_min` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.01812, top_mi=0.0568, max_vif=7.20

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

![joint_trend_agg_min](plots/joint_trend_agg_min.png)

![joint_trend_agg_range](plots/joint_trend_agg_range.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
