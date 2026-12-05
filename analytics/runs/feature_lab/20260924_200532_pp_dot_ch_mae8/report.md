# Feature Lab: pp_dot_ch_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_x_adx` | 0.01893 | 0.0223 |
| 2 | `ma_cross_context__cusum_net_s` | 0.01734 | 0.0124 |
| 3 | `ma_cross_context__dist_low_w2` | 0.01318 | 0.0313 |
| 4 | `ma_geometry_ext__slope_short_std_20` | 0.01264 | 0.0213 |
| 5 | `ma_cross_context__bb_width_20` | 0.00697 | 0.0540 |
| 6 | `ma_cross_context__adx_change_1` | 0.00518 | 0.0277 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00490 | 0.0151 |
| 8 | `ma_cross_context__cusum_fill_pos_s` | 0.00412 | 0.0022 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00412 | 0.0096 |
| 10 | `ma_geometry_ext__ribbon_order` | 0.00366 | 0.0494 |
| 11 | `ma_geometry_ext__px_vs_mid` | 0.00365 | 0.0406 |
| 12 | `ma_geometry_ext__slope_rank_short_100` | 0.00343 | 0.0528 |
| 13 | `ma_cross_context__range_w1` | 0.00319 | 0.0134 |
| 14 | `ma_geometry__dist_lag5` | 0.00292 | 0.0324 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 7.11 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 6.29 ⚠️ |
| `ma_geometry__dist_lag5` | 5.53 ⚠️ |
| `ma_cross_context__cusum_net_s` | 4.02 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 3.58 ✅ |
| `ma_cross_context__vol_rank_200` | 2.66 ✅ |
| `ma_cross_context__dist_low_w2` | 2.33 ✅ |
| `ma_cross_context__vol_x_adx` | 2.24 ✅ |
| `ma_cross_context__range_w1` | 2.22 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.83 ✅ |
| `ma_cross_context__bb_width_20` | 1.74 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.52 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.47 ✅ |
| `ma_cross_context__adx_change_1` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01893, top_mi=0.0540, max_vif=7.11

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

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
