# Feature Lab: mp_20260523_115604_TAO_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TAO/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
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
| 1 | `volatility_pca_pc1` | 0.03602 | 0.0000 |
| 2 | `volatility_agg_max` | 0.01940 | 0.0000 |
| 3 | `sequence_patterns_agg_min` | 0.01350 | 0.0379 |
| 4 | `macd_extended_pca_pc1` | 0.01201 | 0.0162 |
| 5 | `swing_position_agg_std` | 0.01129 | 0.0172 |
| 6 | `macd_extended_pca_pc2` | 0.01087 | 0.0390 |
| 7 | `time_pca_pc2` | 0.00846 | 0.0215 |
| 8 | `returns_pca_pc1` | 0.00729 | 0.0000 |
| 9 | `sequence_patterns_agg_mean` | 0.00435 | 0.0046 |
| 10 | `momentum_agg_max` | 0.00365 | 0.0000 |
| 11 | `volatility_agg_min` | 0.00333 | 0.0095 |
| 12 | `sequence_patterns_agg_range` | 0.00301 | 0.0435 |
| 13 | `regime_agg_min` | 0.00239 | 0.0225 |
| 14 | `trend_agg_min` | 0.00217 | 0.0000 |
| 15 | `trend_agg_range` | 0.00190 | 0.0000 |
| 16 | `returns_agg_range` | 0.00186 | 0.0323 |
| 17 | `multi_timeframe_agg_mean` | 0.00121 | 0.0000 |
| 18 | `microstructure_agg_max` | 0.00041 | 0.0207 |
| 19 | `multi_timeframe_pca_pc1` | 0.00007 | 0.0160 |
| 20 | `microstructure_pca_pc1` | 0.00007 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `returns_pca_pc1` | 7.50 ⚠️ |
| `trend_agg_min` | 7.25 ⚠️ |
| `volatility_pca_pc1` | 6.70 ⚠️ |
| `volatility_agg_max` | 6.33 ⚠️ |
| `microstructure_pca_pc1` | 5.74 ⚠️ |
| `momentum_agg_max` | 4.74 ✅ |
| `macd_extended_pca_pc2` | 3.84 ✅ |
| `multi_timeframe_agg_mean` | 3.61 ✅ |
| `sequence_patterns_agg_mean` | 3.11 ✅ |
| `multi_timeframe_pca_pc1` | 3.05 ✅ |
| `microstructure_agg_max` | 2.72 ✅ |
| `sequence_patterns_agg_min` | 2.51 ✅ |
| `trend_agg_range` | 2.50 ✅ |
| `returns_agg_range` | 1.98 ✅ |
| `sequence_patterns_agg_range` | 1.45 ✅ |
| `swing_position_agg_std` | 1.45 ✅ |
| `volatility_agg_min` | 1.43 ✅ |
| `time_pca_pc2` | 1.28 ✅ |
| `regime_agg_min` | 1.24 ✅ |
| `macd_extended_pca_pc1` | 1.24 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.03602, top_mi=0.0435, max_vif=7.50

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

![joint_sequence_patterns_agg_min](plots/joint_sequence_patterns_agg_min.png)

![joint_volatility_agg_max](plots/joint_volatility_agg_max.png)

![joint_volatility_pca_pc1](plots/joint_volatility_pca_pc1.png)
