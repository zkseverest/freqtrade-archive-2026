# Feature Lab: pp_dot_ch_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02291 | 0.0277 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.01021 | 0.0000 |
| 3 | `ma_geometry__dist` | 0.00912 | 0.0190 |
| 4 | `ma_geometry_ext__bars_to_cross_est` | 0.00764 | 0.0000 |
| 5 | `ma_cross_context__cusum_align_f_s` | 0.00660 | 0.0044 |
| 6 | `ma_geometry_ext__curv_long_10` | 0.00611 | 0.0096 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00588 | 0.0119 |
| 8 | `ma_geometry_ext__dist_reg_r2_10` | 0.00551 | 0.0425 |
| 9 | `ma_geometry__body_to_range` | 0.00489 | 0.0033 |
| 10 | `ma_geometry__upper_wick` | 0.00397 | 0.0000 |
| 11 | `ma_cross_context__parkinson_20` | 0.00326 | 0.0107 |
| 12 | `ma_geometry__dist_lag5` | 0.00295 | 0.0021 |
| 13 | `ma_cross_context__di_plus` | 0.00269 | 0.0082 |
| 14 | `ma_cross_context__range_m1_over_w1` | 0.00240 | 0.0094 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 2.92 ✅ |
| `ma_geometry__dist_lag5` | 2.90 ✅ |
| `ma_cross_context__di_plus` | 2.35 ✅ |
| `ma_cross_context__vol_rank_200` | 1.58 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.50 ✅ |
| `ma_cross_context__cusum_net_s` | 1.44 ✅ |
| `ma_cross_context__parkinson_20` | 1.38 ✅ |
| `ma_geometry__upper_wick` | 1.37 ✅ |
| `ma_geometry__body_to_range` | 1.30 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.28 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.19 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.14 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.04 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02291, top_mi=0.0425, max_vif=2.92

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

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
