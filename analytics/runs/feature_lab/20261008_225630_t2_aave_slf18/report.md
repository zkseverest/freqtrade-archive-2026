# Feature Lab: t2_aave_slf18

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'wma'}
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
| 1 | `ma_geometry__dist_std_20` | 0.00974 | 0.0000 |
| 2 | `ma_cross_context__range_m1_over_w1` | 0.00779 | 0.0284 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.00695 | 0.0114 |
| 4 | `ma_geometry__upper_wick` | 0.00542 | 0.0105 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00474 | 0.0298 |
| 6 | `ma_cross_context__cusum_net_s` | 0.00468 | 0.0154 |
| 7 | `ma_geometry_ext__curv_short_5` | 0.00412 | 0.0056 |
| 8 | `ma_geometry__close_pos_in_bar` | 0.00360 | 0.0189 |
| 9 | `ma_geometry__slope_long_r2_20` | 0.00283 | 0.0000 |
| 10 | `ma_geometry__dist_z_50` | 0.00265 | 0.0000 |
| 11 | `ma_cross_context__adx_rank_200` | 0.00257 | 0.0016 |
| 12 | `ma_geometry__approach_gap` | 0.00234 | 0.0152 |
| 13 | `ma_cross_context__cusum_last_sign_s` | 0.00098 | 0.0081 |
| 14 | `ma_cross_context__bb_width_rank_200` | 0.00080 | 0.0074 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 2.59 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.92 ✅ |
| `ma_geometry__dist_std_20` | 1.82 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.69 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.65 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.54 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.51 ✅ |
| `ma_cross_context__adx_rank_200` | 1.50 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.37 ✅ |
| `ma_geometry__dist_z_50` | 1.24 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.23 ✅ |
| `ma_geometry__upper_wick` | 1.20 ✅ |
| `ma_geometry__approach_gap` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00974, top_mi=0.0298, max_vif=2.59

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

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
