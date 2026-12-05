# Feature Lab: fn3_OP_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'short': 10, 'long': 40, 'kind': 'ema', 'tp_mult': 6.0}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_lag1` | 0.02074 | 0.0000 |
| 2 | `ma_geometry__n_cross_50` | 0.00863 | 0.0490 |
| 3 | `ma_geometry__lower_wick` | 0.00827 | 0.0114 |
| 4 | `ma_cross_context__squeeze_age` | 0.00707 | 0.0000 |
| 5 | `ma_cross_context__adx_change_1` | 0.00639 | 0.0338 |
| 6 | `ma_cross_context__adx_14` | 0.00538 | 0.0000 |
| 7 | `ma_geometry__bar_range` | 0.00509 | 0.0000 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00444 | 0.0339 |
| 9 | `ma_geometry__dist_std_20` | 0.00322 | 0.0155 |
| 10 | `ma_cross_context__atr_change_10` | 0.00295 | 0.0007 |
| 11 | `ma_cross_context__adx_rank_200` | 0.00273 | 0.0023 |
| 12 | `ma_geometry__slope_short_streak` | 0.00239 | 0.0739 |
| 13 | `ma_cross_context__bb_width_rank_200` | 0.00172 | 0.0000 |
| 14 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00103 | 0.0211 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 3.35 ✅ |
| `ma_cross_context__adx_change_1` | 2.95 ✅ |
| `ma_cross_context__adx_rank_200` | 2.58 ✅ |
| `ma_cross_context__adx_slope_5` | 2.43 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.17 ✅ |
| `ma_geometry__bar_range` | 2.08 ✅ |
| `ma_geometry__dist_std_20` | 1.82 ✅ |
| `ma_cross_context__atr_change_10` | 1.67 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.59 ✅ |
| `ma_cross_context__squeeze_age` | 1.52 ✅ |
| `ma_geometry__dist_lag1` | 1.40 ✅ |
| `ma_geometry__lower_wick` | 1.33 ✅ |
| `ma_geometry__slope_short_streak` | 1.27 ✅ |
| `ma_geometry__n_cross_50` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02074, top_mi=0.0739, max_vif=3.35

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

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_n_cross_50](plots/joint_ma_geometry_n_cross_50.png)
