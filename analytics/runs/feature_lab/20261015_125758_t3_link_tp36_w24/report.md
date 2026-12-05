# Feature Lab: t3_link_tp36_w24

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.01918 | 0.0289 |
| 2 | `ma_cross_context__cusum_rate_96` | 0.01434 | 0.0417 |
| 3 | `ma_geometry__upper_wick` | 0.01356 | 0.0000 |
| 4 | `ma_geometry__dist_z_50` | 0.01318 | 0.0000 |
| 5 | `ma_geometry__prev_state_len` | 0.01174 | 0.0306 |
| 6 | `ma_cross_context__gap_high_w1_m1` | 0.00986 | 0.0238 |
| 7 | `ma_geometry_ext__dist_reg_r2_10` | 0.00779 | 0.0066 |
| 8 | `ma_geometry__body_to_range` | 0.00756 | 0.0000 |
| 9 | `ma_cross_context__pos_in_m1` | 0.00659 | 0.0098 |
| 10 | `ma_geometry__dist_acc` | 0.00471 | 0.0043 |
| 11 | `ma_cross_context__cusum_align_f_s` | 0.00422 | 0.0159 |
| 12 | `ma_geometry__slope_long_20` | 0.00420 | 0.0415 |
| 13 | `ma_geometry_ext__xlong_slope_20` | 0.00414 | 0.0089 |
| 14 | `ma_cross_context__cusum_fill_pos_s` | 0.00296 | 0.0032 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 3.63 ✅ |
| `ma_geometry__dist_z_50` | 3.39 ✅ |
| `ma_cross_context__pos_in_m1` | 3.39 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.92 ✅ |
| `ma_geometry__slope_long_20` | 2.88 ✅ |
| `ma_geometry__prev_state_len` | 1.39 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.39 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.31 ✅ |
| `ma_geometry__upper_wick` | 1.29 ✅ |
| `ma_geometry__body_to_range` | 1.28 ✅ |
| `ma_geometry__dist_acc` | 1.27 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.15 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.11 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01918, top_mi=0.0417, max_vif=3.63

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
