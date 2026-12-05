# Feature Lab: mp_20260523_115604_IOTA_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `IOTA/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_pca_pc1` | 0.01345 | 0.0275 |
| 2 | `microstructure_agg_min` | 0.01214 | 0.0000 |
| 3 | `macd_extended_pca_pc2` | 0.01173 | 0.0000 |
| 4 | `sequence_patterns_agg_range` | 0.01067 | 0.0000 |
| 5 | `trend_agg_min` | 0.00776 | 0.0159 |
| 6 | `returns_pca_pc2` | 0.00744 | 0.1068 |
| 7 | `trend_agg_max` | 0.00702 | 0.0000 |
| 8 | `volatility_agg_range` | 0.00597 | 0.0268 |
| 9 | `swing_position_agg_mean` | 0.00485 | 0.0156 |
| 10 | `time_agg_range` | 0.00460 | 0.0000 |
| 11 | `multi_timeframe_agg_min` | 0.00402 | 0.0079 |
| 12 | `swing_position_pca_pc2` | 0.00389 | 0.0000 |
| 13 | `regime_agg_std` | 0.00348 | 0.0000 |
| 14 | `returns_agg_std` | 0.00270 | 0.0105 |
| 15 | `volatility_agg_min` | 0.00258 | 0.0000 |
| 16 | `multi_timeframe_agg_mean` | 0.00160 | 0.0312 |
| 17 | `multi_timeframe_pca_pc1` | 0.00119 | 0.0000 |
| 18 | `time_agg_min` | 0.00105 | 0.0824 |
| 19 | `returns_pca_pc1` | 0.00103 | 0.0272 |
| 20 | `momentum_agg_max` | 0.00019 | 0.0108 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_pca_pc1` | 5.97 ⚠️ |
| `multi_timeframe_pca_pc1` | 5.88 ⚠️ |
| `macd_extended_pca_pc2` | 4.28 ✅ |
| `multi_timeframe_agg_mean` | 4.00 ✅ |
| `momentum_agg_max` | 3.68 ✅ |
| `multi_timeframe_agg_min` | 3.01 ✅ |
| `swing_position_pca_pc2` | 2.95 ✅ |
| `returns_agg_std` | 2.71 ✅ |
| `volatility_agg_range` | 2.38 ✅ |
| `trend_agg_min` | 2.32 ✅ |
| `swing_position_agg_mean` | 2.05 ✅ |
| `trend_agg_max` | 2.04 ✅ |
| `regime_agg_std` | 1.93 ✅ |
| `volatility_agg_min` | 1.88 ✅ |
| `microstructure_agg_min` | 1.75 ✅ |
| `returns_pca_pc2` | 1.48 ✅ |
| `volume_pca_pc1` | 1.28 ✅ |
| `sequence_patterns_agg_range` | 1.24 ✅ |
| `time_agg_range` | 1.18 ✅ |
| `time_agg_min` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01345, top_mi=0.1068, max_vif=5.97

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

![joint_macd_extended_pca_pc2](plots/joint_macd_extended_pca_pc2.png)

![joint_microstructure_agg_min](plots/joint_microstructure_agg_min.png)

![joint_volume_pca_pc1](plots/joint_volume_pca_pc1.png)
