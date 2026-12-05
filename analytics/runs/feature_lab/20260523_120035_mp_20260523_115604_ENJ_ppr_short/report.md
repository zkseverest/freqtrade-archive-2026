# Feature Lab: mp_20260523_115604_ENJ_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ENJ/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **22**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `multi_timeframe_pca_pc2` | 0.01417 | 0.0000 |
| 2 | `microstructure_pca_pc2` | 0.01222 | 0.0631 |
| 3 | `swing_position_agg_range` | 0.00978 | 0.0398 |
| 4 | `volume_pca_pc2` | 0.00924 | 0.0737 |
| 5 | `volatility_agg_min` | 0.00702 | 0.0000 |
| 6 | `multi_timeframe_pca_pc1` | 0.00686 | 0.0000 |
| 7 | `volatility_pca_pc1` | 0.00596 | 0.0269 |
| 8 | `regime_agg_max` | 0.00583 | 0.0000 |
| 9 | `momentum_pca_pc1` | 0.00576 | 0.0000 |
| 10 | `macd_extended_pca_pc1` | 0.00520 | 0.0000 |
| 11 | `returns_agg_std` | 0.00300 | 0.0000 |
| 12 | `macd_extended_agg_range` | 0.00261 | 0.0000 |
| 13 | `swing_position_agg_mean` | 0.00193 | 0.0000 |
| 14 | `microstructure_agg_range` | 0.00179 | 0.0598 |
| 15 | `sequence_patterns_agg_range` | 0.00111 | 0.0174 |
| 16 | `momentum_agg_range` | 0.00107 | 0.0429 |
| 17 | `time_pca_pc1` | 0.00097 | 0.0000 |
| 18 | `macd_extended_pca_pc2` | 0.00095 | 0.0471 |
| 19 | `multi_timeframe_agg_min` | 0.00074 | 0.0000 |
| 20 | `sequence_patterns_agg_min` | 0.00067 | 0.0000 |
| 21 | `ichimoku_pca_pc2` | 0.00031 | 0.0000 |
| 22 | `returns_agg_max` | 0.00027 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_agg_max` | 8.30 ⚠️ |
| `momentum_pca_pc1` | 8.13 ⚠️ |
| `multi_timeframe_pca_pc1` | 5.31 ⚠️ |
| `macd_extended_pca_pc2` | 4.85 ✅ |
| `swing_position_agg_mean` | 4.62 ✅ |
| `volatility_pca_pc1` | 4.12 ✅ |
| `multi_timeframe_pca_pc2` | 4.11 ✅ |
| `volume_pca_pc2` | 4.00 ✅ |
| `returns_agg_std` | 3.91 ✅ |
| `momentum_agg_range` | 3.71 ✅ |
| `swing_position_agg_range` | 3.66 ✅ |
| `regime_agg_max` | 3.53 ✅ |
| `multi_timeframe_agg_min` | 3.18 ✅ |
| `microstructure_agg_range` | 2.54 ✅ |
| `sequence_patterns_agg_min` | 2.33 ✅ |
| `macd_extended_pca_pc1` | 2.14 ✅ |
| `ichimoku_pca_pc2` | 2.06 ✅ |
| `macd_extended_agg_range` | 1.99 ✅ |
| `volatility_agg_min` | 1.72 ✅ |
| `sequence_patterns_agg_range` | 1.52 ✅ |
| `microstructure_pca_pc2` | 1.26 ✅ |
| `time_pca_pc1` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=22, top_perm=0.01417, top_mi=0.0737, max_vif=8.30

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

![joint_microstructure_pca_pc2](plots/joint_microstructure_pca_pc2.png)

![joint_multi_timeframe_pca_pc2](plots/joint_multi_timeframe_pca_pc2.png)

![joint_swing_position_agg_range](plots/joint_swing_position_agg_range.png)
