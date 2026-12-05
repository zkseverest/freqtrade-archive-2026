# Feature Lab: mp_20260523_115604_OP_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `OP/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **64**
- After MI top-N: **64**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_pca_pc2` | 0.05680 | 0.0071 |
| 2 | `sequence_patterns_agg_mean` | 0.01081 | 0.0095 |
| 3 | `sequence_patterns_agg_min` | 0.01034 | 0.0000 |
| 4 | `ichimoku_agg_range` | 0.00939 | 0.0553 |
| 5 | `volume_pca_pc1` | 0.00777 | 0.0000 |
| 6 | `regime_agg_mean` | 0.00643 | 0.0119 |
| 7 | `macd_extended_pca_pc2` | 0.00640 | 0.0000 |
| 8 | `multi_timeframe_agg_max` | 0.00389 | 0.0088 |
| 9 | `momentum_agg_range` | 0.00303 | 0.0000 |
| 10 | `regime_agg_max` | 0.00127 | 0.0585 |
| 11 | `sequence_patterns_agg_range` | 0.00123 | 0.0000 |
| 12 | `microstructure_agg_min` | 0.00113 | 0.0000 |
| 13 | `multi_timeframe_pca_pc2` | 0.00099 | 0.0203 |
| 14 | `macd_extended_agg_min` | 0.00092 | 0.0000 |
| 15 | `momentum_pca_pc1` | 0.00041 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `regime_agg_max` | 9.71 ⚠️ |
| `regime_agg_mean` | 8.83 ⚠️ |
| `momentum_pca_pc1` | 6.10 ⚠️ |
| `macd_extended_pca_pc2` | 5.92 ⚠️ |
| `volume_pca_pc2` | 4.47 ✅ |
| `macd_extended_agg_min` | 4.31 ✅ |
| `sequence_patterns_agg_mean` | 2.80 ✅ |
| `momentum_agg_range` | 2.58 ✅ |
| `sequence_patterns_agg_min` | 2.50 ✅ |
| `multi_timeframe_agg_max` | 2.30 ✅ |
| `multi_timeframe_pca_pc2` | 1.94 ✅ |
| `microstructure_agg_min` | 1.87 ✅ |
| `sequence_patterns_agg_range` | 1.49 ✅ |
| `volume_pca_pc1` | 1.28 ✅ |
| `ichimoku_agg_range` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=15, top_perm=0.05680, top_mi=0.0585, max_vif=9.71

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

![joint_sequence_patterns_agg_mean](plots/joint_sequence_patterns_agg_mean.png)

![joint_sequence_patterns_agg_min](plots/joint_sequence_patterns_agg_min.png)

![joint_volume_pca_pc2](plots/joint_volume_pca_pc2.png)
