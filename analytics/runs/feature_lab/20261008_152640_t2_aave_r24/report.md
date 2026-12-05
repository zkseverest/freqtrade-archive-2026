# Feature Lab: t2_aave_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_plus` | 0.01775 | 0.0673 |
| 2 | `ma_geometry__dist_pct_rank_200` | 0.01107 | 0.0279 |
| 3 | `ma_cross_context__dist_high_w2` | 0.00430 | 0.0069 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00424 | 0.0659 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00362 | 0.0009 |
| 6 | `ma_geometry__approach_gap` | 0.00311 | 0.0144 |
| 7 | `ma_cross_context__vol_rank_200` | 0.00262 | 0.0453 |
| 8 | `ma_cross_context__bars_since_low_w1` | 0.00248 | 0.0284 |
| 9 | `ma_cross_context__cusum_flips_96` | 0.00204 | 0.0860 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00135 | 0.0061 |
| 11 | `ma_geometry__dist_max_20` | 0.00093 | 0.0000 |
| 12 | `ma_cross_context__rvol_ratio_10_50` | 0.00092 | 0.0127 |
| 13 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00078 | 0.0371 |
| 14 | `ma_geometry_ext__curv_short_5` | 0.00076 | 0.0114 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 2.42 ✅ |
| `ma_cross_context__vol_rank_200` | 2.41 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.84 ✅ |
| `ma_cross_context__di_plus` | 1.83 ✅ |
| `ma_geometry__dist_max_20` | 1.72 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.66 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.57 ✅ |
| `ma_cross_context__dist_high_w2` | 1.44 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.37 ✅ |
| `ma_cross_context__adx_slope_5` | 1.31 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.24 ✅ |
| `ma_geometry__approach_gap` | 1.22 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.13 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01775, top_mi=0.0860, max_vif=2.42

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
