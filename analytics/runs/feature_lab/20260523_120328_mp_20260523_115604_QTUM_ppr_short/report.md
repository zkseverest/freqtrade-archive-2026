# Feature Lab: mp_20260523_115604_QTUM_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `QTUM/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **25**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended_agg_range` | 0.02846 | 0.0000 |
| 2 | `volume_pca_pc2` | 0.02596 | 0.0491 |
| 3 | `macd_extended_pca_pc1` | 0.02547 | 0.0283 |
| 4 | `regime_agg_mean` | 0.01905 | 0.0664 |
| 5 | `sequence_patterns_agg_mean` | 0.01724 | 0.0000 |
| 6 | `microstructure_agg_range` | 0.01625 | 0.0334 |
| 7 | `microstructure_pca_pc1` | 0.01231 | 0.0038 |
| 8 | `swing_position_agg_std` | 0.00956 | 0.0608 |
| 9 | `returns_agg_std` | 0.00682 | 0.0000 |
| 10 | `volume_agg_max` | 0.00665 | 0.0685 |
| 11 | `macd_extended_agg_min` | 0.00573 | 0.0000 |
| 12 | `volume_pca_pc1` | 0.00541 | 0.0000 |
| 13 | `momentum_agg_min` | 0.00369 | 0.0197 |
| 14 | `volatility_agg_mean` | 0.00369 | 0.0592 |
| 15 | `sequence_patterns_agg_std` | 0.00360 | 0.0181 |
| 16 | `sequence_patterns_agg_range` | 0.00331 | 0.0281 |
| 17 | `microstructure_pca_pc2` | 0.00246 | 0.0000 |
| 18 | `time_agg_min` | 0.00243 | 0.0629 |
| 19 | `volatility_agg_min` | 0.00224 | 0.0071 |
| 20 | `trend_agg_min` | 0.00212 | 0.0059 |
| 21 | `macd_extended_pca_pc2` | 0.00209 | 0.0367 |
| 22 | `time_pca_pc1` | 0.00180 | 0.0000 |
| 23 | `swing_position_agg_range` | 0.00078 | 0.0000 |
| 24 | `time_agg_range` | 0.00037 | 0.0314 |
| 25 | `returns_pca_pc1` | 0.00028 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position_agg_std` | 7.38 ⚠️ |
| `swing_position_agg_range` | 7.26 ⚠️ |
| `macd_extended_agg_min` | 7.08 ⚠️ |
| `macd_extended_pca_pc2` | 7.00 ⚠️ |
| `sequence_patterns_agg_std` | 6.01 ⚠️ |
| `returns_pca_pc1` | 4.91 ✅ |
| `microstructure_pca_pc1` | 4.47 ✅ |
| `volume_pca_pc2` | 4.04 ✅ |
| `sequence_patterns_agg_range` | 3.77 ✅ |
| `volatility_agg_mean` | 3.64 ✅ |
| `returns_agg_std` | 3.23 ✅ |
| `microstructure_pca_pc2` | 3.11 ✅ |
| `volatility_agg_min` | 2.27 ✅ |
| `sequence_patterns_agg_mean` | 2.27 ✅ |
| `regime_agg_mean` | 2.26 ✅ |
| `momentum_agg_min` | 2.19 ✅ |
| `trend_agg_min` | 2.16 ✅ |
| `microstructure_agg_range` | 2.00 ✅ |
| `macd_extended_pca_pc1` | 1.80 ✅ |
| `macd_extended_agg_range` | 1.56 ✅ |
| `time_agg_range` | 1.47 ✅ |
| `time_pca_pc1` | 1.42 ✅ |
| `volume_pca_pc1` | 1.42 ✅ |
| `time_agg_min` | 1.38 ✅ |
| `volume_agg_max` | 1.29 ✅ |

## Decision

**MODEL_LAB** — final=25, top_perm=0.02846, top_mi=0.0685, max_vif=7.38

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

![joint_macd_extended_pca_pc1](plots/joint_macd_extended_pca_pc1.png)

![joint_volume_pca_pc2](plots/joint_volume_pca_pc2.png)
