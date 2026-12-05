# Feature Lab: mp_20260523_115604_ZEC_ppr_long

**Target:** `atr_hit_21` {'SL_K': 1.0, 'TP_K': 2.0, 'atr_period': 14, 'horizon': 12}
**Pair:** `ZEC/USDT:USDT` | **TF:** `1h` | **Range:** `20250101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **91**
- After quality filter: **91**
- After correlation prune: **67**
- After MI top-N: **67**
- After permutation importance: **16**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `macd_extended_pca_pc2` | 0.01110 | 0.0497 |
| 2 | `volatility_agg_std` | 0.00907 | 0.0000 |
| 3 | `macd_extended_agg_range` | 0.00802 | 0.0855 |
| 4 | `time_pca_pc1` | 0.00773 | 0.0028 |
| 5 | `microstructure_agg_min` | 0.00770 | 0.0279 |
| 6 | `returns_agg_std` | 0.00688 | 0.0114 |
| 7 | `returns_pca_pc1` | 0.00648 | 0.0000 |
| 8 | `multi_timeframe_agg_mean` | 0.00512 | 0.0096 |
| 9 | `swing_position_agg_min` | 0.00391 | 0.0418 |
| 10 | `ichimoku_pca_pc1` | 0.00290 | 0.0000 |
| 11 | `macd_extended_pca_pc1` | 0.00176 | 0.0000 |
| 12 | `microstructure_pca_pc1` | 0.00161 | 0.0000 |
| 13 | `ichimoku_agg_max` | 0.00132 | 0.0000 |
| 14 | `regime_agg_mean` | 0.00118 | 0.0475 |
| 15 | `macd_extended_agg_min` | 0.00116 | 0.0346 |
| 16 | `returns_agg_range` | 0.00040 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ichimoku_pca_pc1` | 9.62 ⚠️ |
| `returns_agg_std` | 7.77 ⚠️ |
| `macd_extended_agg_min` | 6.55 ⚠️ |
| `returns_agg_range` | 6.53 ⚠️ |
| `macd_extended_pca_pc2` | 4.92 ✅ |
| `returns_pca_pc1` | 3.84 ✅ |
| `swing_position_agg_min` | 3.80 ✅ |
| `ichimoku_agg_max` | 3.17 ✅ |
| `microstructure_pca_pc1` | 2.90 ✅ |
| `macd_extended_pca_pc1` | 2.30 ✅ |
| `macd_extended_agg_range` | 2.12 ✅ |
| `volatility_agg_std` | 2.06 ✅ |
| `multi_timeframe_agg_mean` | 2.01 ✅ |
| `regime_agg_mean` | 1.88 ✅ |
| `microstructure_agg_min` | 1.60 ✅ |
| `time_pca_pc1` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=16, top_perm=0.01110, top_mi=0.0855, max_vif=9.62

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

![joint_macd_extended_pca_pc2](plots/joint_macd_extended_pca_pc2.png)

![joint_volatility_agg_std](plots/joint_volatility_agg_std.png)
