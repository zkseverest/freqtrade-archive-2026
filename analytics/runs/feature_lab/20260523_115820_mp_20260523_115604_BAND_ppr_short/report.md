# Feature Lab: mp_20260523_115604_BAND_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BAND/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended_agg_range` | 0.04587 | 0.0478 |
| 2 | `returns_pca_pc2` | 0.01240 | 0.0795 |
| 3 | `regime_agg_max` | 0.01161 | 0.0000 |
| 4 | `momentum_agg_max` | 0.01106 | 0.0000 |
| 5 | `time_pca_pc1` | 0.01006 | 0.0000 |
| 6 | `regime_pca_pc2` | 0.00967 | 0.0632 |
| 7 | `swing_position_pca_pc2` | 0.00864 | 0.0000 |
| 8 | `macd_extended_pca_pc1` | 0.00777 | 0.0254 |
| 9 | `time_agg_min` | 0.00738 | 0.0087 |
| 10 | `macd_extended_pca_pc2` | 0.00663 | 0.0202 |
| 11 | `regime_pca_pc1` | 0.00654 | 0.0261 |
| 12 | `volume_agg_max` | 0.00365 | 0.0000 |
| 13 | `swing_position_agg_range` | 0.00354 | 0.0286 |
| 14 | `multi_timeframe_pca_pc2` | 0.00297 | 0.1001 |
| 15 | `returns_pca_pc1` | 0.00271 | 0.0533 |
| 16 | `volume_pca_pc2` | 0.00251 | 0.0058 |
| 17 | `sequence_patterns_pca_pc2` | 0.00231 | 0.0000 |
| 18 | `volatility_agg_min` | 0.00214 | 0.0177 |
| 19 | `volatility_agg_std` | 0.00192 | 0.0000 |
| 20 | `time_agg_range` | 0.00180 | 0.0010 |
| 21 | `ichimoku_agg_max` | 0.00165 | 0.0000 |
| 22 | `volume_agg_mean` | 0.00164 | 0.0027 |
| 23 | `ichimoku_agg_min` | 0.00161 | 0.0000 |
| 24 | `returns_agg_max` | 0.00141 | 0.0000 |
| 25 | `microstructure_pca_pc2` | 0.00046 | 0.0133 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_pca_pc1` | 9.01 ⚠️ |
| `returns_agg_max` | 6.75 ⚠️ |
| `macd_extended_pca_pc2` | 6.72 ⚠️ |
| `ichimoku_agg_min` | 5.62 ⚠️ |
| `momentum_agg_max` | 5.00 ⚠️ |
| `regime_pca_pc1` | 4.98 ✅ |
| `volume_pca_pc2` | 4.91 ✅ |
| `swing_position_pca_pc2` | 4.88 ✅ |
| `regime_pca_pc2` | 4.31 ✅ |
| `ichimoku_agg_max` | 3.77 ✅ |
| `volatility_agg_std` | 3.61 ✅ |
| `volume_agg_max` | 3.60 ✅ |
| `regime_agg_max` | 3.42 ✅ |
| `multi_timeframe_pca_pc2` | 3.10 ✅ |
| `volume_agg_mean` | 3.00 ✅ |
| `swing_position_agg_range` | 2.68 ✅ |
| `sequence_patterns_pca_pc2` | 2.33 ✅ |
| `returns_pca_pc2` | 2.20 ✅ |
| `microstructure_pca_pc2` | 2.19 ✅ |
| `macd_extended_agg_range` | 2.08 ✅ |
| `volatility_agg_min` | 2.03 ✅ |
| `macd_extended_pca_pc1` | 1.53 ✅ |
| `time_pca_pc1` | 1.46 ✅ |
| `time_agg_range` | 1.39 ✅ |
| `time_agg_min` | 1.24 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.04587, top_mi=0.1001, max_vif=9.01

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

![joint_macd_extended_agg_range](plots/joint_macd_extended_agg_range.png)

![joint_regime_agg_max](plots/joint_regime_agg_max.png)

![joint_returns_pca_pc2](plots/joint_returns_pca_pc2.png)
