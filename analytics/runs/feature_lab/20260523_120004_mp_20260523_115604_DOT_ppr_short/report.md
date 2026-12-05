# Feature Lab: mp_20260523_115604_DOT_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `DOT/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **15**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `returns_pca_pc2` | 0.06787 | 0.0196 |
| 2 | `time_agg_min` | 0.02302 | 0.1075 |
| 3 | `sequence_patterns_pca_pc2` | 0.01265 | 0.0120 |
| 4 | `regime_agg_min` | 0.00723 | 0.0000 |
| 5 | `volatility_agg_min` | 0.00671 | 0.0000 |
| 6 | `microstructure_agg_max` | 0.00666 | 0.0000 |
| 7 | `time_pca_pc1` | 0.00646 | 0.0394 |
| 8 | `macd_extended_agg_min` | 0.00594 | 0.0000 |
| 9 | `time_pca_pc2` | 0.00559 | 0.0321 |
| 10 | `swing_position_agg_std` | 0.00497 | 0.0380 |
| 11 | `momentum_agg_min` | 0.00452 | 0.0000 |
| 12 | `trend_agg_min` | 0.00415 | 0.0979 |
| 13 | `volatility_agg_std` | 0.00182 | 0.0000 |
| 14 | `volatility_pca_pc1` | 0.00037 | 0.0000 |
| 15 | `momentum_pca_pc1` | 0.00020 | 0.0036 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `volatility_agg_std` | 5.05 ⚠️ |
| `volatility_pca_pc1` | 4.69 ✅ |
| `momentum_pca_pc1` | 2.96 ✅ |
| `macd_extended_agg_min` | 2.51 ✅ |
| `trend_agg_min` | 2.08 ✅ |
| `sequence_patterns_pca_pc2` | 1.96 ✅ |
| `returns_pca_pc2` | 1.79 ✅ |
| `microstructure_agg_max` | 1.78 ✅ |
| `momentum_agg_min` | 1.55 ✅ |
| `regime_agg_min` | 1.52 ✅ |
| `volatility_agg_min` | 1.51 ✅ |
| `swing_position_agg_std` | 1.46 ✅ |
| `time_agg_min` | 1.20 ✅ |
| `time_pca_pc2` | 1.15 ✅ |
| `time_pca_pc1` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=15, top_perm=0.06787, top_mi=0.1075, max_vif=5.05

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

![joint_returns_pca_pc2](plots/joint_returns_pca_pc2.png)

![joint_sequence_patterns_pca_pc2](plots/joint_sequence_patterns_pca_pc2.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
