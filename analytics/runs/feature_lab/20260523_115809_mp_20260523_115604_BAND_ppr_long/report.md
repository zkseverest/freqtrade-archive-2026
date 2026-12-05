# Feature Lab: mp_20260523_115604_BAND_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BAND/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **67**
- After MI top-N: **67**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volatility_agg_std` | 0.02502 | 0.0114 |
| 2 | `swing_position_agg_range` | 0.02089 | 0.0000 |
| 3 | `macd_extended_agg_range` | 0.01754 | 0.0000 |
| 4 | `multi_timeframe_pca_pc2` | 0.01627 | 0.0478 |
| 5 | `swing_position_pca_pc2` | 0.01113 | 0.0038 |
| 6 | `volume_pca_pc1` | 0.01088 | 0.0562 |
| 7 | `returns_pca_pc2` | 0.00875 | 0.0080 |
| 8 | `sequence_patterns_agg_mean` | 0.00564 | 0.0000 |
| 9 | `regime_agg_mean` | 0.00430 | 0.0000 |
| 10 | `macd_extended_agg_min` | 0.00368 | 0.0000 |
| 11 | `time_agg_min` | 0.00284 | 0.0137 |
| 12 | `trend_agg_range` | 0.00266 | 0.0138 |
| 13 | `volume_agg_range` | 0.00248 | 0.1015 |
| 14 | `microstructure_agg_range` | 0.00239 | 0.0140 |
| 15 | `microstructure_pca_pc2` | 0.00163 | 0.0000 |
| 16 | `returns_agg_std` | 0.00158 | 0.0099 |
| 17 | `time_pca_pc2` | 0.00131 | 0.0000 |
| 18 | `sequence_patterns_agg_std` | 0.00067 | 0.0000 |
| 19 | `volatility_pca_pc2` | 0.00048 | 0.0033 |
| 20 | `volume_agg_max` | 0.00043 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility_pca_pc2` | 7.94 ⚠️ |
| `macd_extended_agg_min` | 5.10 ⚠️ |
| `volatility_agg_std` | 4.09 ✅ |
| `multi_timeframe_pca_pc2` | 2.89 ✅ |
| `returns_agg_std` | 2.88 ✅ |
| `microstructure_agg_range` | 2.84 ✅ |
| `microstructure_pca_pc2` | 2.78 ✅ |
| `sequence_patterns_agg_mean` | 2.61 ✅ |
| `volume_agg_max` | 2.44 ✅ |
| `swing_position_agg_range` | 2.38 ✅ |
| `swing_position_pca_pc2` | 2.03 ✅ |
| `trend_agg_range` | 1.98 ✅ |
| `volume_agg_range` | 1.90 ✅ |
| `regime_agg_mean` | 1.83 ✅ |
| `macd_extended_agg_range` | 1.77 ✅ |
| `returns_pca_pc2` | 1.71 ✅ |
| `sequence_patterns_agg_std` | 1.46 ✅ |
| `volume_pca_pc1` | 1.23 ✅ |
| `time_pca_pc2` | 1.17 ✅ |
| `time_agg_min` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.02502, top_mi=0.1015, max_vif=7.94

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

![joint_swing_position_agg_range](plots/joint_swing_position_agg_range.png)

![joint_volatility_agg_std](plots/joint_volatility_agg_std.png)
