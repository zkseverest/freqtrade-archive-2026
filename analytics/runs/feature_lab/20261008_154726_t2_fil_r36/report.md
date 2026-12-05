# Feature Lab: t2_fil_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `FIL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__dist_reg_r2_10` | 0.00913 | 0.0046 |
| 2 | `ma_geometry__lower_wick` | 0.00699 | 0.0412 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.00497 | 0.0539 |
| 4 | `ma_geometry__dist_lag5` | 0.00463 | 0.0315 |
| 5 | `ma_geometry__body_to_range` | 0.00444 | 0.0211 |
| 6 | `ma_geometry_ext__bars_to_cross_est` | 0.00420 | 0.0499 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.00415 | 0.0296 |
| 8 | `ma_geometry__slope_long_20` | 0.00358 | 0.0049 |
| 9 | `ma_geometry_ext__ribbon_width` | 0.00290 | 0.0239 |
| 10 | `ma_geometry__slope_long_r2_20` | 0.00252 | 0.0122 |
| 11 | `ma_cross_context__cusum_net_f` | 0.00229 | 0.0097 |
| 12 | `ma_cross_context__dist_low_w2` | 0.00161 | 0.0227 |
| 13 | `ma_geometry__prev_state_len` | 0.00151 | 0.0155 |
| 14 | `ma_cross_context__pos_in_w2` | 0.00113 | 0.0141 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 3.80 ✅ |
| `ma_geometry__dist_lag5` | 3.15 ✅ |
| `ma_cross_context__pos_in_w2` | 2.93 ✅ |
| `ma_cross_context__dist_low_w2` | 2.48 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.99 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.50 ✅ |
| `ma_geometry__prev_state_len` | 1.46 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.39 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.31 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.25 ✅ |
| `ma_geometry__lower_wick` | 1.18 ✅ |
| `ma_cross_context__cusum_net_f` | 1.15 ✅ |
| `ma_geometry__body_to_range` | 1.15 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00913, top_mi=0.0539, max_vif=3.80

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
