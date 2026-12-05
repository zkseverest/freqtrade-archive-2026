# Feature Lab: ma2h_dash_own

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 3.0, 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **129**
- After correlation prune: **102**
- After MI top-N: **60**
- After permutation importance: **19**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.00520 | 0.0956 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.00497 | 0.0431 |
| 3 | `ma_geometry__upper_wick` | 0.00497 | 0.0154 |
| 4 | `ma_geometry__n_cross_100` | 0.00464 | 0.0949 |
| 5 | `ma_cross_context__di_ratio` | 0.00444 | 0.0050 |
| 6 | `ma_geometry__bar_above_long` | 0.00298 | 0.0120 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00297 | 0.0346 |
| 8 | `ma_geometry__prev_state_len` | 0.00283 | 0.1233 |
| 9 | `ma_cross_context__dist_high_w1` | 0.00229 | 0.0388 |
| 10 | `ma_cross_context__pos_in_m1` | 0.00228 | 0.0356 |
| 11 | `ma_geometry_ext__slope_short_std_20` | 0.00089 | 0.0056 |
| 12 | `ma_geometry_ext__px_above_short_frac_20` | 0.00071 | 0.0596 |
| 13 | `ma_cross_context__cusum_last_sign_f` | 0.00050 | 0.0059 |
| 14 | `ma_cross_context__bb_width_rank_200` | 0.00049 | 0.0088 |
| 15 | `ma_geometry__n_cross_50` | 0.00043 | 0.0563 |
| 16 | `ma_geometry__dist_pct` | 0.00040 | 0.0667 |
| 17 | `ma_cross_context__dist_low_w1` | 0.00015 | 0.0983 |
| 18 | `ma_cross_context__cusum_rate_96` | 0.00015 | 0.0909 |
| 19 | `ma_cross_context__break_w1_x_dir` | 0.00000 | 0.0032 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.73 ✅ |
| `ma_geometry__bar_above_long` | 3.42 ✅ |
| `ma_cross_context__vol_rank_200` | 3.34 ✅ |
| `ma_cross_context__cusum_last_sign_f` | 2.69 ✅ |
| `ma_cross_context__di_ratio` | 2.61 ✅ |
| `ma_geometry__n_cross_100` | 2.61 ✅ |
| `ma_geometry__n_cross_50` | 2.46 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.15 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.05 ✅ |
| `ma_cross_context__dist_low_w1` | 1.91 ✅ |
| `ma_cross_context__pos_in_m1` | 1.89 ✅ |
| `ma_cross_context__dist_high_w1` | 1.80 ✅ |
| `ma_geometry__dist_pct` | 1.76 ✅ |
| `ma_geometry__prev_state_len` | 1.55 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.49 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.37 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_cross_context__break_w1_x_dir` | 1.22 ✅ |
| `ma_geometry__upper_wick` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=19, top_perm=0.00520, top_mi=0.1233, max_vif=3.73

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
