# Feature Lab: mp_20260523_115604_HBAR_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `HBAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `multi_timeframe_pca_pc2` | 0.03323 | 0.0133 |
| 2 | `regime_pca_pc1` | 0.00982 | 0.0136 |
| 3 | `multi_timeframe_agg_mean` | 0.00657 | 0.0326 |
| 4 | `ichimoku_agg_min` | 0.00338 | 0.0041 |
| 5 | `ichimoku_agg_range` | 0.00238 | 0.0106 |
| 6 | `microstructure_pca_pc2` | 0.00215 | 0.0014 |
| 7 | `regime_agg_max` | 0.00214 | 0.0023 |
| 8 | `multi_timeframe_agg_range` | 0.00195 | 0.4205 |
| 9 | `momentum_agg_max` | 0.00191 | 0.0114 |
| 10 | `swing_position_agg_mean` | 0.00165 | 0.0000 |
| 11 | `sequence_patterns_agg_range` | 0.00124 | 0.0010 |
| 12 | `swing_position_agg_min` | 0.00117 | 0.0000 |
| 13 | `returns_agg_std` | 0.00102 | 0.0031 |
| 14 | `trend_agg_min` | 0.00073 | 0.0000 |
| 15 | `returns_agg_range` | 0.00064 | 0.0000 |
| 16 | `returns_pca_pc1` | 0.00032 | 0.0000 |
| 17 | `microstructure_agg_mean` | 0.00026 | 0.0019 |
| 18 | `microstructure_agg_range` | 0.00025 | 0.0172 |
| 19 | `volatility_pca_pc2` | 0.00019 | 0.0128 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_range` | 9.47 ⚠️ |
| `ichimoku_agg_min` | 8.98 ⚠️ |
| `volatility_pca_pc2` | 8.91 ⚠️ |
| `returns_agg_std` | 7.00 ⚠️ |
| `multi_timeframe_agg_mean` | 6.51 ⚠️ |
| `returns_pca_pc1` | 6.47 ⚠️ |
| `returns_agg_range` | 6.36 ⚠️ |
| `ichimoku_agg_range` | 4.93 ✅ |
| `swing_position_agg_min` | 4.32 ✅ |
| `momentum_agg_max` | 3.76 ✅ |
| `regime_pca_pc1` | 3.62 ✅ |
| `regime_agg_max` | 2.99 ✅ |
| `microstructure_agg_mean` | 2.59 ✅ |
| `multi_timeframe_pca_pc2` | 2.40 ✅ |
| `trend_agg_min` | 2.20 ✅ |
| `microstructure_pca_pc2` | 2.18 ✅ |
| `swing_position_agg_mean` | 2.04 ✅ |
| `microstructure_agg_range` | 1.55 ✅ |
| `sequence_patterns_agg_range` | 1.32 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.03323, top_mi=0.4205, max_vif=9.47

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

![joint_multi_timeframe_agg_mean](plots/joint_multi_timeframe_agg_mean.png)

![joint_multi_timeframe_pca_pc2](plots/joint_multi_timeframe_pca_pc2.png)

![joint_regime_pca_pc1](plots/joint_regime_pca_pc1.png)
