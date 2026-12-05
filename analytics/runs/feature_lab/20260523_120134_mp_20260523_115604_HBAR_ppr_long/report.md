# Feature Lab: mp_20260523_115604_HBAR_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `HBAR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_agg_min` | 0.03642 | 0.0685 |
| 2 | `returns_pca_pc2` | 0.03535 | 0.0281 |
| 3 | `macd_extended_pca_pc1` | 0.01453 | 0.0000 |
| 4 | `regime_agg_max` | 0.01070 | 0.0000 |
| 5 | `ichimoku_agg_range` | 0.00656 | 0.0114 |
| 6 | `multi_timeframe_pca_pc1` | 0.00634 | 0.0460 |
| 7 | `trend_agg_min` | 0.00621 | 0.0000 |
| 8 | `volume_pca_pc2` | 0.00540 | 0.0075 |
| 9 | `multi_timeframe_pca_pc2` | 0.00494 | 0.0000 |
| 10 | `microstructure_agg_min` | 0.00331 | 0.0000 |
| 11 | `momentum_agg_min` | 0.00258 | 0.0626 |
| 12 | `macd_extended_agg_range` | 0.00223 | 0.0230 |
| 13 | `sequence_patterns_pca_pc2` | 0.00201 | 0.0000 |
| 14 | `macd_extended_pca_pc2` | 0.00174 | 0.0037 |
| 15 | `momentum_pca_pc1` | 0.00162 | 0.0000 |
| 16 | `multi_timeframe_agg_max` | 0.00158 | 0.0000 |
| 17 | `multi_timeframe_agg_min` | 0.00130 | 0.0389 |
| 18 | `swing_position_agg_min` | 0.00109 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_max` | 8.60 ⚠️ |
| `multi_timeframe_pca_pc1` | 6.26 ⚠️ |
| `volume_pca_pc2` | 5.92 ⚠️ |
| `momentum_pca_pc1` | 4.97 ✅ |
| `macd_extended_pca_pc2` | 4.82 ✅ |
| `swing_position_agg_min` | 4.05 ✅ |
| `multi_timeframe_agg_min` | 3.17 ✅ |
| `momentum_agg_min` | 2.82 ✅ |
| `sequence_patterns_pca_pc2` | 2.45 ✅ |
| `regime_agg_max` | 2.34 ✅ |
| `multi_timeframe_pca_pc2` | 2.28 ✅ |
| `trend_agg_min` | 2.21 ✅ |
| `returns_pca_pc2` | 2.10 ✅ |
| `microstructure_agg_min` | 1.97 ✅ |
| `macd_extended_pca_pc1` | 1.93 ✅ |
| `macd_extended_agg_range` | 1.47 ✅ |
| `volume_agg_min` | 1.44 ✅ |
| `ichimoku_agg_range` | 1.38 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.03642, top_mi=0.0685, max_vif=8.60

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

![joint_macd_extended_pca_pc1](plots/joint_macd_extended_pca_pc1.png)

![joint_returns_pca_pc2](plots/joint_returns_pca_pc2.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
