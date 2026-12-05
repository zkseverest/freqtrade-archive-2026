# Feature Lab: pp_near_ch_r24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__close_pos_in_bar` | 0.01380 | 0.0289 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.01265 | 0.0609 |
| 3 | `ma_geometry__dist_max_20` | 0.01246 | 0.0563 |
| 4 | `ma_cross_context__pos_in_w1` | 0.01013 | 0.0114 |
| 5 | `ma_cross_context__dist_low_w2` | 0.00981 | 0.0918 |
| 6 | `ma_geometry_ext__curv_long_10` | 0.00766 | 0.0385 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00652 | 0.0251 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00553 | 0.0567 |
| 9 | `ma_cross_context__rvol_ratio_10_50` | 0.00518 | 0.0257 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00395 | 0.1102 |
| 11 | `ma_cross_context__dist_low_w1` | 0.00359 | 0.0491 |
| 12 | `ma_geometry__dist_min_20` | 0.00331 | 0.0260 |
| 13 | `ma_cross_context__cusum_fill_neg_s` | 0.00281 | 0.0345 |
| 14 | `ma_geometry_ext__slope_short_std_20` | 0.00251 | 0.0504 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__curv_long_10` | 6.36 ⚠️ |
| `ma_geometry__dist_min_20` | 5.08 ⚠️ |
| `ma_cross_context__dist_low_w1` | 4.79 ✅ |
| `ma_geometry__dist_max_20` | 4.52 ✅ |
| `ma_cross_context__pos_in_w1` | 3.84 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.75 ✅ |
| `ma_cross_context__vol_x_adx` | 2.01 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.84 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.78 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.72 ✅ |
| `ma_cross_context__dist_low_w2` | 1.61 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.60 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.54 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.38 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01380, top_mi=0.1102, max_vif=6.36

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
