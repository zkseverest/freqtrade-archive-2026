# Feature Lab: mp_20260523_115604_1INCH_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `1INCH/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **26**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `regime_agg_min` | 0.03269 | 0.0045 |
| 2 | `ichimoku_pca_pc2` | 0.01689 | 0.0656 |
| 3 | `time_pca_pc2` | 0.01570 | 0.0000 |
| 4 | `ichimoku_agg_range` | 0.01437 | 0.0407 |
| 5 | `sequence_patterns_agg_mean` | 0.01256 | 0.0000 |
| 6 | `multi_timeframe_pca_pc1` | 0.01042 | 0.0477 |
| 7 | `regime_agg_mean` | 0.00950 | 0.0000 |
| 8 | `microstructure_agg_mean` | 0.00901 | 0.0000 |
| 9 | `volatility_pca_pc1` | 0.00677 | 0.0621 |
| 10 | `time_agg_min` | 0.00663 | 0.0542 |
| 11 | `macd_extended_agg_min` | 0.00641 | 0.0396 |
| 12 | `sequence_patterns_pca_pc2` | 0.00575 | 0.0116 |
| 13 | `returns_pca_pc2` | 0.00547 | 0.0253 |
| 14 | `macd_extended_pca_pc2` | 0.00501 | 0.0000 |
| 15 | `regime_pca_pc1` | 0.00379 | 0.0937 |
| 16 | `microstructure_pca_pc1` | 0.00351 | 0.0000 |
| 17 | `volatility_agg_min` | 0.00347 | 0.0678 |
| 18 | `sequence_patterns_agg_min` | 0.00290 | 0.0816 |
| 19 | `volume_pca_pc2` | 0.00289 | 0.0000 |
| 20 | `momentum_agg_max` | 0.00286 | 0.0000 |
| 21 | `swing_position_agg_std` | 0.00238 | 0.0000 |
| 22 | `multi_timeframe_agg_std` | 0.00163 | 0.0103 |
| 23 | `ichimoku_pca_pc1` | 0.00089 | 0.0231 |
| 24 | `sequence_patterns_agg_std` | 0.00080 | 0.0130 |
| 25 | `returns_agg_range` | 0.00027 | 0.0000 |
| 26 | `volume_agg_max` | 0.00006 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `macd_extended_agg_min` | 7.08 ⚠️ |
| `microstructure_pca_pc1` | 6.99 ⚠️ |
| `multi_timeframe_agg_std` | 6.36 ⚠️ |
| `ichimoku_pca_pc1` | 6.27 ⚠️ |
| `regime_pca_pc1` | 5.91 ⚠️ |
| `microstructure_agg_mean` | 5.02 ⚠️ |
| `multi_timeframe_pca_pc1` | 4.48 ✅ |
| `volume_pca_pc2` | 4.30 ✅ |
| `macd_extended_pca_pc2` | 3.94 ✅ |
| `regime_agg_mean` | 3.70 ✅ |
| `momentum_agg_max` | 3.11 ✅ |
| `sequence_patterns_agg_std` | 2.89 ✅ |
| `ichimoku_agg_range` | 2.81 ✅ |
| `sequence_patterns_agg_min` | 2.70 ✅ |
| `volatility_pca_pc1` | 2.44 ✅ |
| `ichimoku_pca_pc2` | 2.34 ✅ |
| `returns_agg_range` | 2.34 ✅ |
| `sequence_patterns_agg_mean` | 2.10 ✅ |
| `sequence_patterns_pca_pc2` | 2.06 ✅ |
| `swing_position_agg_std` | 2.00 ✅ |
| `volume_agg_max` | 1.94 ✅ |
| `returns_pca_pc2` | 1.91 ✅ |
| `volatility_agg_min` | 1.82 ✅ |
| `regime_agg_min` | 1.61 ✅ |
| `time_pca_pc2` | 1.30 ✅ |
| `time_agg_min` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.03269, top_mi=0.0937, max_vif=7.08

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

![joint_regime_agg_min](plots/joint_regime_agg_min.png)

![joint_time_pca_pc2](plots/joint_time_pca_pc2.png)
