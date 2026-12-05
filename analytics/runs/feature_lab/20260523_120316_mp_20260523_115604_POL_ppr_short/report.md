# Feature Lab: mp_20260523_115604_POL_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `POL/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **17**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `time_agg_min` | 0.02659 | 0.0056 |
| 2 | `regime_pca_pc2` | 0.01169 | 0.0488 |
| 3 | `macd_extended_agg_min` | 0.01117 | 0.0068 |
| 4 | `sequence_patterns_agg_mean` | 0.00978 | 0.0000 |
| 5 | `regime_pca_pc1` | 0.00717 | 0.0690 |
| 6 | `momentum_agg_max` | 0.00636 | 0.0031 |
| 7 | `volume_pca_pc2` | 0.00435 | 0.0000 |
| 8 | `time_pca_pc1` | 0.00358 | 0.0140 |
| 9 | `sequence_patterns_agg_min` | 0.00356 | 0.0430 |
| 10 | `swing_position_agg_range` | 0.00346 | 0.0061 |
| 11 | `multi_timeframe_agg_max` | 0.00174 | 0.0176 |
| 12 | `volatility_pca_pc2` | 0.00154 | 0.0294 |
| 13 | `trend_agg_min` | 0.00144 | 0.0000 |
| 14 | `swing_position_agg_std` | 0.00135 | 0.0479 |
| 15 | `returns_agg_min` | 0.00111 | 0.0000 |
| 16 | `volatility_agg_min` | 0.00091 | 0.0298 |
| 17 | `sequence_patterns_pca_pc2` | 0.00073 | 0.0412 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `swing_position_agg_range` | 9.84 ⚠️ |
| `swing_position_agg_std` | 9.55 ⚠️ |
| `volatility_pca_pc2` | 9.08 ⚠️ |
| `returns_agg_min` | 8.47 ⚠️ |
| `momentum_agg_max` | 4.53 ✅ |
| `multi_timeframe_agg_max` | 4.22 ✅ |
| `macd_extended_agg_min` | 3.65 ✅ |
| `volume_pca_pc2` | 3.32 ✅ |
| `regime_pca_pc2` | 3.20 ✅ |
| `regime_pca_pc1` | 2.92 ✅ |
| `trend_agg_min` | 1.93 ✅ |
| `volatility_agg_min` | 1.80 ✅ |
| `sequence_patterns_agg_min` | 1.79 ✅ |
| `sequence_patterns_pca_pc2` | 1.69 ✅ |
| `sequence_patterns_agg_mean` | 1.39 ✅ |
| `time_agg_min` | 1.20 ✅ |
| `time_pca_pc1` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=17, top_perm=0.02659, top_mi=0.0690, max_vif=9.84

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

![joint_macd_extended_agg_min](plots/joint_macd_extended_agg_min.png)

![joint_regime_pca_pc2](plots/joint_regime_pca_pc2.png)

![joint_time_agg_min](plots/joint_time_agg_min.png)
