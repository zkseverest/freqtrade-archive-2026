# Feature Lab: mp_20260523_115604_ZEC_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ZEC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **65**
- After MI top-N: **65**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `sequence_patterns_agg_mean` | 0.02573 | 0.0373 |
| 2 | `regime_agg_max` | 0.01888 | 0.0279 |
| 3 | `regime_agg_min` | 0.01673 | 0.0000 |
| 4 | `sequence_patterns_pca_pc1` | 0.01625 | 0.0152 |
| 5 | `sequence_patterns_agg_min` | 0.01505 | 0.0157 |
| 6 | `sequence_patterns_agg_std` | 0.01393 | 0.0000 |
| 7 | `volatility_agg_mean` | 0.00887 | 0.0531 |
| 8 | `regime_pca_pc2` | 0.00666 | 0.0586 |
| 9 | `trend_agg_min` | 0.00505 | 0.0000 |
| 10 | `momentum_agg_min` | 0.00420 | 0.0000 |
| 11 | `sequence_patterns_agg_range` | 0.00350 | 0.0339 |
| 12 | `sequence_patterns_pca_pc2` | 0.00298 | 0.0020 |
| 13 | `swing_position_agg_range` | 0.00291 | 0.0000 |
| 14 | `returns_agg_range` | 0.00289 | 0.0373 |
| 15 | `returns_pca_pc1` | 0.00216 | 0.0336 |
| 16 | `multi_timeframe_agg_std` | 0.00202 | 0.0000 |
| 17 | `volume_agg_min` | 0.00151 | 0.0000 |
| 18 | `microstructure_agg_mean` | 0.00080 | 0.0664 |
| 19 | `multi_timeframe_agg_min` | 0.00052 | 0.0000 |
| 20 | `trend_pca_pc2` | 0.00037 | 0.0000 |
| 21 | `multi_timeframe_pca_pc2` | 0.00019 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_std` | 7.31 ⚠️ |
| `volatility_agg_mean` | 7.22 ⚠️ |
| `regime_pca_pc2` | 6.94 ⚠️ |
| `multi_timeframe_pca_pc2` | 6.45 ⚠️ |
| `sequence_patterns_pca_pc1` | 6.38 ⚠️ |
| `sequence_patterns_agg_min` | 5.19 ⚠️ |
| `sequence_patterns_agg_std` | 4.97 ✅ |
| `returns_pca_pc1` | 4.36 ✅ |
| `volume_agg_min` | 4.31 ✅ |
| `sequence_patterns_agg_range` | 3.69 ✅ |
| `momentum_agg_min` | 3.11 ✅ |
| `microstructure_agg_mean` | 3.03 ✅ |
| `regime_agg_max` | 3.00 ✅ |
| `trend_agg_min` | 2.76 ✅ |
| `trend_pca_pc2` | 2.07 ✅ |
| `swing_position_agg_range` | 1.96 ✅ |
| `multi_timeframe_agg_min` | 1.77 ✅ |
| `sequence_patterns_agg_mean` | 1.69 ✅ |
| `returns_agg_range` | 1.55 ✅ |
| `regime_agg_min` | 1.46 ✅ |
| `sequence_patterns_pca_pc2` | 1.34 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.02573, top_mi=0.0664, max_vif=7.31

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

![joint_regime_agg_max](plots/joint_regime_agg_max.png)

![joint_regime_agg_min](plots/joint_regime_agg_min.png)

![joint_sequence_patterns_agg_mean](plots/joint_sequence_patterns_agg_mean.png)
