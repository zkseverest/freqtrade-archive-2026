# Feature Lab: mp_20260523_115604_SUSHI_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `SUSHI/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **66**
- After MI top-N: **66**
- After permutation importance: **23**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_pca_pc1` | 0.01588 | 0.0000 |
| 2 | `sequence_patterns_pca_pc1` | 0.01368 | 0.0295 |
| 3 | `momentum_agg_max` | 0.01351 | 0.0000 |
| 4 | `time_agg_min` | 0.00745 | 0.0321 |
| 5 | `time_agg_range` | 0.00610 | 0.0830 |
| 6 | `time_pca_pc2` | 0.00533 | 0.0670 |
| 7 | `volume_agg_max` | 0.00498 | 0.0620 |
| 8 | `returns_pca_pc2` | 0.00470 | 0.0658 |
| 9 | `ichimoku_agg_range` | 0.00388 | 0.0000 |
| 10 | `volatility_agg_range` | 0.00323 | 0.0702 |
| 11 | `regime_agg_mean` | 0.00298 | 0.0000 |
| 12 | `ichimoku_agg_min` | 0.00292 | 0.0000 |
| 13 | `trend_agg_range` | 0.00276 | 0.0000 |
| 14 | `microstructure_agg_max` | 0.00274 | 0.0000 |
| 15 | `microstructure_pca_pc1` | 0.00224 | 0.0004 |
| 16 | `macd_extended_agg_range` | 0.00164 | 0.0004 |
| 17 | `returns_pca_pc1` | 0.00154 | 0.0084 |
| 18 | `regime_pca_pc1` | 0.00110 | 0.0000 |
| 19 | `swing_position_agg_std` | 0.00097 | 0.0000 |
| 20 | `regime_pca_pc2` | 0.00077 | 0.0182 |
| 21 | `multi_timeframe_agg_range` | 0.00036 | 0.0000 |
| 22 | `microstructure_agg_min` | 0.00012 | 0.0552 |
| 23 | `returns_agg_std` | 0.00005 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_agg_min` | 8.94 ⚠️ |
| `multi_timeframe_agg_range` | 7.43 ⚠️ |
| `regime_pca_pc1` | 6.99 ⚠️ |
| `returns_pca_pc1` | 6.62 ⚠️ |
| `microstructure_pca_pc1` | 6.57 ⚠️ |
| `regime_pca_pc2` | 5.74 ⚠️ |
| `ichimoku_agg_range` | 5.27 ⚠️ |
| `momentum_agg_max` | 4.82 ✅ |
| `regime_agg_mean` | 4.26 ✅ |
| `sequence_patterns_pca_pc1` | 3.62 ✅ |
| `microstructure_agg_min` | 3.52 ✅ |
| `trend_agg_range` | 3.36 ✅ |
| `microstructure_agg_max` | 2.62 ✅ |
| `returns_agg_std` | 2.06 ✅ |
| `macd_extended_agg_range` | 1.97 ✅ |
| `volatility_agg_range` | 1.94 ✅ |
| `returns_pca_pc2` | 1.85 ✅ |
| `time_pca_pc2` | 1.69 ✅ |
| `time_agg_range` | 1.58 ✅ |
| `swing_position_agg_std` | 1.55 ✅ |
| `volume_pca_pc1` | 1.54 ✅ |
| `volume_agg_max` | 1.11 ✅ |
| `time_agg_min` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=23, top_perm=0.01588, top_mi=0.0830, max_vif=8.94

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

![joint_momentum_agg_max](plots/joint_momentum_agg_max.png)

![joint_sequence_patterns_pca_pc1](plots/joint_sequence_patterns_pca_pc1.png)

![joint_volume_pca_pc1](plots/joint_volume_pca_pc1.png)
