# Feature Lab: pp_near_ch_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.01979 | 0.0809 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.01690 | 0.0209 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.01313 | 0.0820 |
| 4 | `ma_cross_context__vol_x_adx` | 0.01219 | 0.1030 |
| 5 | `ma_geometry_ext__slope_rank_short_100` | 0.00857 | 0.0174 |
| 6 | `ma_geometry__dist_max_20` | 0.00850 | 0.0168 |
| 7 | `ma_cross_context__di_plus` | 0.00798 | 0.0107 |
| 8 | `ma_geometry__prev_state_len` | 0.00716 | 0.0064 |
| 9 | `ma_cross_context__adx_28` | 0.00674 | 0.0364 |
| 10 | `ma_cross_context__range_m1_over_w1` | 0.00667 | 0.0363 |
| 11 | `ma_cross_context__pos_in_w1` | 0.00627 | 0.0086 |
| 12 | `ma_geometry_ext__slope_short_std_20` | 0.00495 | 0.0639 |
| 13 | `ma_cross_context__bb_width_20` | 0.00433 | 0.0907 |
| 14 | `ma_geometry__n_cross_100` | 0.00404 | 0.0449 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 4.21 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.24 ✅ |
| `ma_cross_context__pos_in_w1` | 2.80 ✅ |
| `ma_cross_context__di_plus` | 2.48 ✅ |
| `ma_geometry__dist_max_20` | 2.24 ✅ |
| `ma_cross_context__vol_x_adx` | 2.13 ✅ |
| `ma_cross_context__bb_width_20` | 2.04 ✅ |
| `ma_cross_context__adx_28` | 1.71 ✅ |
| `ma_cross_context__dist_low_w2` | 1.60 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.54 ✅ |
| `ma_geometry__n_cross_100` | 1.54 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.48 ✅ |
| `ma_geometry__prev_state_len` | 1.43 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01979, top_mi=0.1030, max_vif=4.21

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
