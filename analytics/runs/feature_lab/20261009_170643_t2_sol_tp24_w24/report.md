# Feature Lab: t2_sol_tp24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.03728 | 0.0537 |
| 2 | `ma_cross_context__range_w1` | 0.03052 | 0.0127 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.01126 | 0.0000 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00929 | 0.0160 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00887 | 0.0068 |
| 6 | `ma_cross_context__atr_change_10` | 0.00830 | 0.0119 |
| 7 | `ma_cross_context__cusum_align_f_s` | 0.00635 | 0.0626 |
| 8 | `ma_geometry_ext__curv_long_10` | 0.00620 | 0.0081 |
| 9 | `ma_geometry__dist_lag5` | 0.00483 | 0.0000 |
| 10 | `ma_geometry__lower_wick` | 0.00469 | 0.0000 |
| 11 | `ma_cross_context__cusum_flips_96` | 0.00468 | 0.0067 |
| 12 | `ma_cross_context__cusum_fill_pos_s` | 0.00425 | 0.0226 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00375 | 0.0255 |
| 14 | `ma_geometry_ext__px_above_short_frac_20` | 0.00371 | 0.0242 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__curv_long_10` | 4.22 ✅ |
| `ma_geometry__dist_lag5` | 4.19 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.58 ✅ |
| `ma_cross_context__bb_width_20` | 2.26 ✅ |
| `ma_cross_context__atr_change_10` | 1.51 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.41 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.40 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.39 ✅ |
| `ma_cross_context__range_w1` | 1.37 ✅ |
| `ma_cross_context__adx_slope_5` | 1.14 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.14 ✅ |
| `ma_geometry__lower_wick` | 1.13 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03728, top_mi=0.0626, max_vif=4.22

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
