# Feature Lab: mp_20260523_115604_TON_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TON/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **20**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `momentum_agg_max` | 0.01311 | 0.0000 |
| 2 | `volume_agg_max` | 0.01276 | 0.0000 |
| 3 | `volatility_pca_pc2` | 0.01043 | 0.0368 |
| 4 | `regime_agg_range` | 0.00838 | 0.0824 |
| 5 | `swing_position_agg_range` | 0.00618 | 0.0000 |
| 6 | `microstructure_pca_pc2` | 0.00584 | 0.0224 |
| 7 | `macd_extended_agg_min` | 0.00498 | 0.0099 |
| 8 | `swing_position_agg_min` | 0.00436 | 0.0055 |
| 9 | `ichimoku_agg_range` | 0.00435 | 0.0031 |
| 10 | `returns_agg_std` | 0.00341 | 0.0189 |
| 11 | `ichimoku_pca_pc1` | 0.00330 | 0.0000 |
| 12 | `sequence_patterns_agg_range` | 0.00270 | 0.0000 |
| 13 | `multi_timeframe_pca_pc1` | 0.00235 | 0.0000 |
| 14 | `multi_timeframe_pca_pc2` | 0.00229 | 0.0171 |
| 15 | `returns_agg_range` | 0.00205 | 0.0454 |
| 16 | `macd_extended_pca_pc1` | 0.00202 | 0.0000 |
| 17 | `multi_timeframe_agg_min` | 0.00122 | 0.0372 |
| 18 | `trend_agg_min` | 0.00067 | 0.0509 |
| 19 | `microstructure_agg_min` | 0.00043 | 0.0176 |
| 20 | `microstructure_agg_max` | 0.00020 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_pca_pc1` | 8.46 ⚠️ |
| `volatility_pca_pc2` | 8.08 ⚠️ |
| `macd_extended_agg_min` | 5.99 ⚠️ |
| `returns_agg_std` | 5.73 ⚠️ |
| `returns_agg_range` | 5.49 ⚠️ |
| `multi_timeframe_pca_pc1` | 5.35 ⚠️ |
| `momentum_agg_max` | 3.85 ✅ |
| `microstructure_pca_pc2` | 3.66 ✅ |
| `swing_position_agg_min` | 3.58 ✅ |
| `multi_timeframe_agg_min` | 3.04 ✅ |
| `microstructure_agg_min` | 2.96 ✅ |
| `multi_timeframe_pca_pc2` | 2.72 ✅ |
| `trend_agg_min` | 2.50 ✅ |
| `macd_extended_pca_pc1` | 2.05 ✅ |
| `ichimoku_agg_range` | 1.78 ✅ |
| `microstructure_agg_max` | 1.71 ✅ |
| `swing_position_agg_range` | 1.58 ✅ |
| `regime_agg_range` | 1.52 ✅ |
| `volume_agg_max` | 1.37 ✅ |
| `sequence_patterns_agg_range` | 1.27 ✅ |

## Decision

**MODEL_LAB** — final=20, top_perm=0.01311, top_mi=0.0824, max_vif=8.46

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

![joint_volatility_pca_pc2](plots/joint_volatility_pca_pc2.png)

![joint_volume_agg_max](plots/joint_volume_agg_max.png)
