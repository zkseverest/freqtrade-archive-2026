# Feature Lab: mp_20260523_115604_TRX_ppr_short

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `TRX/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **63**
- After MI top-N: **63**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `volume_agg_min` | 0.01340 | 0.0513 |
| 2 | `volatility_pca_pc1` | 0.01101 | 0.0517 |
| 3 | `swing_position_pca_pc2` | 0.01037 | 0.0535 |
| 4 | `returns_agg_range` | 0.00681 | 0.0000 |
| 5 | `swing_position_agg_mean` | 0.00485 | 0.0429 |
| 6 | `multi_timeframe_pca_pc2` | 0.00466 | 0.0000 |
| 7 | `trend_agg_max` | 0.00240 | 0.0147 |
| 8 | `multi_timeframe_agg_max` | 0.00185 | 0.0000 |
| 9 | `macd_extended_agg_min` | 0.00177 | 0.0000 |
| 10 | `time_agg_min` | 0.00156 | 0.0048 |
| 11 | `macd_extended_agg_range` | 0.00129 | 0.1330 |
| 12 | `regime_agg_range` | 0.00126 | 0.0392 |
| 13 | `microstructure_agg_mean` | 0.00082 | 0.0108 |
| 14 | `swing_position_agg_min` | 0.00066 | 0.0363 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `multi_timeframe_agg_max` | 5.62 ⚠️ |
| `volatility_pca_pc1` | 4.15 ✅ |
| `macd_extended_agg_min` | 3.55 ✅ |
| `multi_timeframe_pca_pc2` | 3.52 ✅ |
| `swing_position_pca_pc2` | 2.25 ✅ |
| `trend_agg_max` | 2.25 ✅ |
| `swing_position_agg_min` | 2.20 ✅ |
| `microstructure_agg_mean` | 2.16 ✅ |
| `regime_agg_range` | 1.89 ✅ |
| `returns_agg_range` | 1.71 ✅ |
| `macd_extended_agg_range` | 1.63 ✅ |
| `swing_position_agg_mean` | 1.55 ✅ |
| `volume_agg_min` | 1.20 ✅ |
| `time_agg_min` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01340, top_mi=0.1330, max_vif=5.62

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

![joint_swing_position_pca_pc2](plots/joint_swing_position_pca_pc2.png)

![joint_volatility_pca_pc1](plots/joint_volatility_pca_pc1.png)

![joint_volume_agg_min](plots/joint_volume_agg_min.png)
