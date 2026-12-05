# Feature Lab: ma2h_xlm_own

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 2.5, 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'ema'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **21**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__ribbon_width` | 0.01338 | 0.0088 |
| 2 | `ma_geometry__bar_range` | 0.01293 | 0.0000 |
| 3 | `ma_cross_context__cusum_rate_96` | 0.00983 | 0.0522 |
| 4 | `ma_geometry__upper_wick` | 0.00732 | 0.0355 |
| 5 | `ma_cross_context__parkinson_20` | 0.00726 | 0.3114 |
| 6 | `ma_cross_context__gap_high_w1_m1` | 0.00719 | 0.0553 |
| 7 | `ma_cross_context__range_w1` | 0.00554 | 0.0122 |
| 8 | `ma_geometry__dist_pct_rank_200` | 0.00517 | 0.0000 |
| 9 | `ma_geometry__lower_wick` | 0.00505 | 0.0276 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00458 | 0.0246 |
| 11 | `ma_cross_context__cusum_flips_96` | 0.00437 | 0.0400 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00330 | 0.0795 |
| 13 | `ma_geometry__n_cross_50` | 0.00249 | 0.0305 |
| 14 | `ma_cross_context__squeeze_age` | 0.00194 | 0.0000 |
| 15 | `ma_geometry__dist_std_20` | 0.00189 | 0.0077 |
| 16 | `ma_cross_context__pos_in_m1` | 0.00068 | 0.0034 |
| 17 | `ma_cross_context__cusum_fill_pos_s` | 0.00060 | 0.0019 |
| 18 | `ma_cross_context__vol_rank_200` | 0.00045 | 0.0756 |
| 19 | `ma_geometry__dist_min_20` | 0.00043 | 0.0031 |
| 20 | `ma_cross_context__adx_change_1` | 0.00032 | 0.0593 |
| 21 | `ma_cross_context__break_w1_x_dir` | 0.00031 | 0.0115 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__gap_high_w1_m1` | 3.74 ✅ |
| `ma_geometry__dist_std_20` | 2.84 ✅ |
| `ma_cross_context__cusum_rate_96` | 2.65 ✅ |
| `ma_cross_context__cusum_flips_96` | 2.35 ✅ |
| `ma_cross_context__pos_in_m1` | 2.23 ✅ |
| `ma_geometry__dist_min_20` | 2.21 ✅ |
| `ma_cross_context__vol_rank_200` | 2.10 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.01 ✅ |
| `ma_geometry__bar_range` | 1.89 ✅ |
| `ma_cross_context__adx_change_1` | 1.65 ✅ |
| `ma_cross_context__range_w1` | 1.52 ✅ |
| `ma_geometry__n_cross_50` | 1.51 ✅ |
| `ma_cross_context__break_w1_x_dir` | 1.48 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.44 ✅ |
| `ma_cross_context__parkinson_20` | 1.42 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.39 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.39 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.34 ✅ |
| `ma_cross_context__squeeze_age` | 1.34 ✅ |
| `ma_geometry__lower_wick` | 1.31 ✅ |
| `ma_geometry__upper_wick` | 1.25 ✅ |

## Decision

**MODEL_LAB** — final=21, top_perm=0.01338, top_mi=0.3114, max_vif=3.74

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

![joint_ma_cross_context_cusum_rate_96](plots/joint_ma_cross_context_cusum_rate_96.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
