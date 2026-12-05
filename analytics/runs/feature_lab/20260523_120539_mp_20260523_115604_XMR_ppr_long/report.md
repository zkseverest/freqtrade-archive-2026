# Feature Lab: mp_20260523_115604_XMR_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `XMR/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_agg_max` | 0.02404 | 0.0399 |
| 2 | `sequence_patterns_agg_mean` | 0.02244 | 0.0283 |
| 3 | `sequence_patterns_agg_min` | 0.02000 | 0.0244 |
| 4 | `volume_pca_pc2` | 0.01378 | 0.0049 |
| 5 | `microstructure_agg_max` | 0.01312 | 0.0206 |
| 6 | `returns_pca_pc2` | 0.00894 | 0.0421 |
| 7 | `time_pca_pc2` | 0.00749 | 0.0000 |
| 8 | `returns_agg_min` | 0.00663 | 0.0000 |
| 9 | `time_agg_min` | 0.00642 | 0.0147 |
| 10 | `swing_position_agg_std` | 0.00481 | 0.0171 |
| 11 | `microstructure_pca_pc2` | 0.00410 | 0.0480 |
| 12 | `microstructure_pca_pc1` | 0.00376 | 0.0000 |
| 13 | `regime_pca_pc2` | 0.00341 | 0.0000 |
| 14 | `momentum_agg_max` | 0.00283 | 0.0000 |
| 15 | `volume_agg_min` | 0.00240 | 0.0345 |
| 16 | `swing_position_agg_min` | 0.00235 | 0.0327 |
| 17 | `trend_agg_range` | 0.00184 | 0.0323 |
| 18 | `ichimoku_agg_max` | 0.00163 | 0.0339 |
| 19 | `volatility_agg_min` | 0.00155 | 0.0383 |
| 20 | `volatility_pca_pc1` | 0.00123 | 0.0000 |
| 21 | `macd_extended_pca_pc1` | 0.00085 | 0.0001 |
| 22 | `regime_agg_min` | 0.00049 | 0.0000 |
| 23 | `macd_extended_agg_min` | 0.00014 | 0.0732 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `microstructure_pca_pc1` | 5.68 ⚠️ |
| `returns_agg_min` | 5.44 ⚠️ |
| `microstructure_pca_pc2` | 5.21 ⚠️ |
| `macd_extended_agg_min` | 4.80 ✅ |
| `volume_pca_pc2` | 4.60 ✅ |
| `momentum_agg_max` | 4.01 ✅ |
| `regime_pca_pc2` | 3.56 ✅ |
| `volatility_pca_pc1` | 3.44 ✅ |
| `swing_position_agg_min` | 3.35 ✅ |
| `microstructure_agg_max` | 3.30 ✅ |
| `ichimoku_agg_max` | 3.01 ✅ |
| `sequence_patterns_agg_mean` | 2.99 ✅ |
| `trend_agg_range` | 2.79 ✅ |
| `sequence_patterns_agg_min` | 2.27 ✅ |
| `volume_agg_max` | 2.11 ✅ |
| `macd_extended_pca_pc1` | 1.82 ✅ |
| `returns_pca_pc2` | 1.67 ✅ |
| `volatility_agg_min` | 1.56 ✅ |
| `regime_agg_min` | 1.51 ✅ |
| `volume_agg_min` | 1.46 ✅ |
| `swing_position_agg_std` | 1.29 ✅ |
| `time_agg_min` | 1.16 ✅ |
| `time_pca_pc2` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.02404, top_mi=0.0732, max_vif=5.68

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

![joint_volume_agg_max](plots/joint_volume_agg_max.png)
