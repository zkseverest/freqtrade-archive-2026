# Feature Lab: t2_ada_r96

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_14` | 0.01390 | 0.0179 |
| 2 | `ma_geometry__dist_max_20` | 0.01217 | 0.0369 |
| 3 | `ma_geometry__dist_pct_rank_200` | 0.01194 | 0.0042 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.00934 | 0.0114 |
| 5 | `ma_cross_context__bars_since_high_w1` | 0.00862 | 0.0236 |
| 6 | `ma_cross_context__adx_change_1` | 0.00754 | 0.0310 |
| 7 | `ma_geometry_ext__px_above_short_frac_20` | 0.00718 | 0.0160 |
| 8 | `ma_geometry_ext__curv_short_5` | 0.00686 | 0.0528 |
| 9 | `ma_cross_context__parkinson_20` | 0.00516 | 0.2198 |
| 10 | `ma_cross_context__range_m1_over_w1` | 0.00419 | 0.0139 |
| 11 | `ma_cross_context__bars_since_low_w1` | 0.00292 | 0.0709 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00284 | 0.0499 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00267 | 0.0474 |
| 14 | `ma_geometry__upper_wick` | 0.00168 | 0.0401 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 3.34 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 3.26 ✅ |
| `ma_cross_context__adx_rank_200` | 3.20 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.81 ✅ |
| `ma_geometry__dist_max_20` | 2.24 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 2.07 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.66 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.44 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.29 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.28 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.27 ✅ |
| `ma_cross_context__adx_change_1` | 1.22 ✅ |
| `ma_cross_context__parkinson_20` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01390, top_mi=0.2198, max_vif=3.34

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
