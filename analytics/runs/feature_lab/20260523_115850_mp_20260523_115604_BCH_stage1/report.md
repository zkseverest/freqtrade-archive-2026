# Feature Lab: mp_20260523_115604_BCH_stage1

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `BCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ichimoku_pca_pc2` | 0.03596 | 0.0141 |
| 2 | `microstructure_agg_mean` | 0.00982 | 0.0136 |
| 3 | `volume_agg_max` | 0.00955 | 0.0197 |
| 4 | `multi_timeframe_agg_min` | 0.00566 | 0.2408 |
| 5 | `swing_position_pca_pc2` | 0.00446 | 0.0034 |
| 6 | `multi_timeframe_pca_pc1` | 0.00445 | 0.0860 |
| 7 | `multi_timeframe_agg_mean` | 0.00425 | 0.0364 |
| 8 | `sequence_patterns_agg_range` | 0.00306 | 0.0170 |
| 9 | `time_agg_range` | 0.00266 | 0.0000 |
| 10 | `sequence_patterns_agg_std` | 0.00237 | 0.0000 |
| 11 | `returns_pca_pc2` | 0.00231 | 0.0133 |
| 12 | `momentum_agg_min` | 0.00211 | 0.0089 |
| 13 | `volatility_agg_range` | 0.00163 | 0.0000 |
| 14 | `microstructure_agg_range` | 0.00109 | 0.0054 |
| 15 | `returns_pca_pc1` | 0.00103 | 0.0071 |
| 16 | `microstructure_pca_pc2` | 0.00090 | 0.0000 |
| 17 | `sequence_patterns_pca_pc2` | 0.00077 | 0.0092 |
| 18 | `returns_agg_range` | 0.00061 | 0.0000 |
| 19 | `ichimoku_agg_range` | 0.00055 | 0.0024 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_pca_pc1` | 5.43 ⚠️ |
| `sequence_patterns_agg_std` | 3.55 ✅ |
| `sequence_patterns_agg_range` | 3.39 ✅ |
| `swing_position_pca_pc2` | 3.36 ✅ |
| `multi_timeframe_agg_min` | 2.98 ✅ |
| `microstructure_agg_mean` | 2.68 ✅ |
| `returns_pca_pc1` | 2.32 ✅ |
| `multi_timeframe_agg_mean` | 2.28 ✅ |
| `microstructure_pca_pc2` | 2.20 ✅ |
| `ichimoku_pca_pc2` | 1.83 ✅ |
| `volatility_agg_range` | 1.81 ✅ |
| `returns_agg_range` | 1.59 ✅ |
| `momentum_agg_min` | 1.52 ✅ |
| `returns_pca_pc2` | 1.44 ✅ |
| `sequence_patterns_pca_pc2` | 1.44 ✅ |
| `ichimoku_agg_range` | 1.40 ✅ |
| `microstructure_agg_range` | 1.28 ✅ |
| `volume_agg_max` | 1.08 ✅ |
| `time_agg_range` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.03596, top_mi=0.2408, max_vif=5.43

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

![joint_ichimoku_pca_pc2](plots/joint_ichimoku_pca_pc2.png)

![joint_microstructure_agg_mean](plots/joint_microstructure_agg_mean.png)

![joint_volume_agg_max](plots/joint_volume_agg_max.png)
