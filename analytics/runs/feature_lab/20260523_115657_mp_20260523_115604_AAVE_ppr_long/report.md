# Feature Lab: mp_20260523_115604_AAVE_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `AAVE/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_pca_pc2` | 0.03716 | 0.0483 |
| 2 | `volume_pca_pc2` | 0.02182 | 0.0069 |
| 3 | `ichimoku_agg_min` | 0.01372 | 0.0287 |
| 4 | `volume_agg_min` | 0.01275 | 0.0448 |
| 5 | `multi_timeframe_agg_std` | 0.01156 | 0.0556 |
| 6 | `regime_agg_max` | 0.00955 | 0.0334 |
| 7 | `regime_agg_mean` | 0.00782 | 0.0000 |
| 8 | `returns_agg_max` | 0.00730 | 0.1000 |
| 9 | `macd_extended_pca_pc1` | 0.00719 | 0.0195 |
| 10 | `microstructure_agg_min` | 0.00625 | 0.0062 |
| 11 | `time_pca_pc1` | 0.00583 | 0.0199 |
| 12 | `volume_agg_max` | 0.00427 | 0.0496 |
| 13 | `multi_timeframe_agg_min` | 0.00402 | 0.0945 |
| 14 | `microstructure_agg_max` | 0.00312 | 0.0000 |
| 15 | `swing_position_agg_range` | 0.00205 | 0.0000 |
| 16 | `sequence_patterns_agg_mean` | 0.00188 | 0.0200 |
| 17 | `returns_agg_min` | 0.00092 | 0.0000 |
| 18 | `volatility_agg_max` | 0.00090 | 0.0174 |
| 19 | `multi_timeframe_pca_pc1` | 0.00065 | 0.0000 |
| 20 | `microstructure_pca_pc2` | 0.00029 | 0.0081 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure_pca_pc2` | 8.07 ⚠️ |
| `regime_agg_mean` | 7.46 ⚠️ |
| `regime_agg_max` | 7.09 ⚠️ |
| `volume_pca_pc2` | 5.91 ⚠️ |
| `multi_timeframe_pca_pc1` | 5.66 ⚠️ |
| `returns_agg_min` | 5.14 ⚠️ |
| `returns_agg_max` | 4.86 ✅ |
| `microstructure_agg_min` | 4.61 ✅ |
| `multi_timeframe_agg_std` | 3.92 ✅ |
| `microstructure_agg_max` | 3.28 ✅ |
| `ichimoku_agg_min` | 3.27 ✅ |
| `multi_timeframe_agg_min` | 3.14 ✅ |
| `sequence_patterns_agg_mean` | 1.90 ✅ |
| `volatility_agg_max` | 1.85 ✅ |
| `swing_position_agg_range` | 1.76 ✅ |
| `macd_extended_pca_pc1` | 1.51 ✅ |
| `volume_agg_min` | 1.48 ✅ |
| `volume_agg_max` | 1.13 ✅ |
| `time_pca_pc2` | 1.13 ✅ |
| `time_pca_pc1` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03716, top_mi=0.1000, max_vif=8.07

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

![joint_time_pca_pc2](plots/joint_time_pca_pc2.png)

![joint_volume_pca_pc2](plots/joint_volume_pca_pc2.png)
