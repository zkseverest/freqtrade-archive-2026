# Feature Lab: mp_20260523_115604_ENJ_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ENJ/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `multi_timeframe_pca_pc2` | 0.00888 | 0.0224 |
| 2 | `multi_timeframe_pca_pc1` | 0.00775 | 0.0672 |
| 3 | `trend_agg_min` | 0.00679 | 0.0000 |
| 4 | `macd_extended_agg_range` | 0.00525 | 0.0002 |
| 5 | `regime_pca_pc2` | 0.00449 | 0.0183 |
| 6 | `trend_pca_pc2` | 0.00444 | 0.0215 |
| 7 | `multi_timeframe_agg_min` | 0.00346 | 0.1132 |
| 8 | `volatility_agg_std` | 0.00215 | 0.0003 |
| 9 | `microstructure_agg_min` | 0.00198 | 0.0100 |
| 10 | `momentum_agg_max` | 0.00196 | 0.0014 |
| 11 | `trend_pca_pc1` | 0.00159 | 0.0020 |
| 12 | `sequence_patterns_agg_range` | 0.00147 | 0.0176 |
| 13 | `time_agg_min` | 0.00062 | 0.0235 |
| 14 | `volume_pca_pc1` | 0.00051 | 0.0010 |
| 15 | `sequence_patterns_pca_pc2` | 0.00042 | 0.0044 |
| 16 | `returns_agg_min` | 0.00026 | 0.0082 |
| 17 | `swing_position_pca_pc2` | 0.00025 | 0.0161 |
| 18 | `ichimoku_agg_range` | 0.00017 | 0.0096 |
| 19 | `ichimoku_pca_pc1` | 0.00015 | 0.0060 |
| 20 | `multi_timeframe_agg_mean` | 0.00007 | 0.0313 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `trend_pca_pc1` | 8.49 ⚠️ |
| `ichimoku_pca_pc1` | 7.91 ⚠️ |
| `returns_agg_min` | 5.70 ⚠️ |
| `multi_timeframe_pca_pc1` | 4.98 ✅ |
| `swing_position_pca_pc2` | 3.60 ✅ |
| `momentum_agg_max` | 3.51 ✅ |
| `regime_pca_pc2` | 3.48 ✅ |
| `multi_timeframe_agg_min` | 3.25 ✅ |
| `multi_timeframe_pca_pc2` | 2.94 ✅ |
| `volatility_agg_std` | 2.81 ✅ |
| `multi_timeframe_agg_mean` | 2.48 ✅ |
| `trend_pca_pc2` | 2.48 ✅ |
| `trend_agg_min` | 2.39 ✅ |
| `ichimoku_agg_range` | 1.63 ✅ |
| `macd_extended_agg_range` | 1.60 ✅ |
| `sequence_patterns_pca_pc2` | 1.40 ✅ |
| `volume_pca_pc1` | 1.32 ✅ |
| `microstructure_agg_min` | 1.26 ✅ |
| `sequence_patterns_agg_range` | 1.25 ✅ |
| `time_agg_min` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.00888, top_mi=0.1132, max_vif=8.49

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

![joint_multi_timeframe_pca_pc1](plots/joint_multi_timeframe_pca_pc1.png)

![joint_multi_timeframe_pca_pc2](plots/joint_multi_timeframe_pca_pc2.png)

![joint_trend_agg_min](plots/joint_trend_agg_min.png)
