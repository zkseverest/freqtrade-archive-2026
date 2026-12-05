# Feature Lab: mp_20260523_115604_BTC_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BTC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **71**
- After MI top-N: **71**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku_agg_range` | 0.00830 | 0.0040 |
| 2 | `regime_pca_pc1` | 0.00804 | 0.0112 |
| 3 | `microstructure_agg_max` | 0.00802 | 0.0105 |
| 4 | `regime_pca_pc2` | 0.00797 | 0.0177 |
| 5 | `trend_pca_pc2` | 0.00637 | 0.0096 |
| 6 | `multi_timeframe_agg_std` | 0.00511 | 0.2763 |
| 7 | `returns_agg_std` | 0.00353 | 0.0157 |
| 8 | `regime_agg_min` | 0.00344 | 0.0223 |
| 9 | `momentum_agg_max` | 0.00291 | 0.0259 |
| 10 | `ichimoku_pca_pc1` | 0.00173 | 0.0000 |
| 11 | `returns_pca_pc1` | 0.00152 | 0.0067 |
| 12 | `volume_pca_pc2` | 0.00148 | 0.0000 |
| 13 | `macd_extended_agg_range` | 0.00113 | 0.0000 |
| 14 | `time_agg_range` | 0.00086 | 0.0522 |
| 15 | `macd_extended_agg_mean` | 0.00085 | 0.0000 |
| 16 | `microstructure_agg_min` | 0.00083 | 0.0016 |
| 17 | `microstructure_pca_pc2` | 0.00051 | 0.0087 |
| 18 | `sequence_patterns_agg_range` | 0.00046 | 0.0060 |
| 19 | `volatility_agg_mean` | 0.00030 | 0.0070 |
| 20 | `volume_agg_range` | 0.00021 | 0.0027 |
| 21 | `returns_pca_pc2` | 0.00014 | 0.0000 |
| 22 | `sequence_patterns_agg_mean` | 0.00012 | 0.0000 |
| 23 | `regime_agg_range` | 0.00006 | 0.0087 |
| 24 | `volume_agg_mean` | 0.00004 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_pca_pc1` | 9.11 ⚠️ |
| `returns_pca_pc1` | 6.55 ⚠️ |
| `ichimoku_pca_pc1` | 6.13 ⚠️ |
| `volume_pca_pc2` | 5.50 ⚠️ |
| `regime_pca_pc2` | 4.84 ✅ |
| `volatility_agg_mean` | 4.79 ✅ |
| `trend_pca_pc2` | 4.67 ✅ |
| `regime_agg_range` | 4.13 ✅ |
| `multi_timeframe_agg_std` | 4.06 ✅ |
| `volume_agg_mean` | 3.62 ✅ |
| `macd_extended_agg_mean` | 3.43 ✅ |
| `macd_extended_agg_range` | 3.19 ✅ |
| `microstructure_pca_pc2` | 2.92 ✅ |
| `microstructure_agg_min` | 2.88 ✅ |
| `microstructure_agg_max` | 2.36 ✅ |
| `ichimoku_agg_range` | 2.09 ✅ |
| `volume_agg_range` | 2.04 ✅ |
| `returns_agg_std` | 2.01 ✅ |
| `momentum_agg_max` | 1.63 ✅ |
| `returns_pca_pc2` | 1.57 ✅ |
| `regime_agg_min` | 1.46 ✅ |
| `sequence_patterns_agg_mean` | 1.40 ✅ |
| `sequence_patterns_agg_range` | 1.22 ✅ |
| `time_agg_range` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.00830, top_mi=0.2763, max_vif=9.11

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

![joint_ichimoku_agg_range](plots/joint_ichimoku_agg_range.png)

![joint_microstructure_agg_max](plots/joint_microstructure_agg_max.png)

![joint_regime_pca_pc1](plots/joint_regime_pca_pc1.png)
