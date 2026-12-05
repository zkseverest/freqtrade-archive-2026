# Feature Lab: zec6_e520_r_h24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.01611 | 0.0336 |
| 2 | `ma_geometry_ext__bars_to_cross_est` | 0.01407 | 0.0377 |
| 3 | `ma_geometry__px_vs_long_pct` | 0.00889 | 0.0338 |
| 4 | `ma_cross_context__adx_fast_slow` | 0.00713 | 0.0446 |
| 5 | `ma_geometry__n_cross_100` | 0.00606 | 0.0236 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00502 | 0.0849 |
| 7 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00451 | 0.0308 |
| 8 | `ma_geometry_ext__ribbon_width` | 0.00374 | 0.0108 |
| 9 | `ma_cross_context__cusum_fill_pos_s` | 0.00364 | 0.0356 |
| 10 | `ma_cross_context__parkinson_20` | 0.00355 | 0.2622 |
| 11 | `ma_cross_context__bb_width_20` | 0.00334 | 0.2076 |
| 12 | `ma_geometry__approach_gap` | 0.00333 | 0.0006 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00292 | 0.0349 |
| 14 | `ma_cross_context__atr_change_10` | 0.00244 | 0.0396 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.69 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.48 ⚠️ |
| `ma_cross_context__rvol_ratio_10_50` | 2.11 ✅ |
| `ma_cross_context__atr_change_10` | 2.00 ✅ |
| `ma_geometry__approach_gap` | 1.95 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.82 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.81 ✅ |
| `ma_cross_context__vol_rank_200` | 1.79 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.75 ✅ |
| `ma_geometry__px_vs_long_pct` | 1.56 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.28 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.19 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.18 ✅ |
| `ma_geometry__n_cross_100` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01611, top_mi=0.2622, max_vif=5.69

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)

![joint_ma_geometry_px_vs_long_pct](plots/joint_ma_geometry_px_vs_long_pct.png)
