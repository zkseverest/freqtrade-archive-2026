# Feature Lab: pp_near_ch_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'margin', 'tp_mult': 5.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__upper_wick` | 0.01162 | 0.0000 |
| 2 | `ma_geometry__slope_long_r2_20` | 0.01023 | 0.0000 |
| 3 | `ma_cross_context__dist_low_m1` | 0.01001 | 0.0420 |
| 4 | `ma_geometry_ext__slope_rank_short_100` | 0.00990 | 0.0546 |
| 5 | `ma_cross_context__vol_x_adx` | 0.00873 | 0.0450 |
| 6 | `ma_cross_context__range_m1_over_w1` | 0.00751 | 0.0316 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00677 | 0.0000 |
| 8 | `ma_geometry__dist_pct_rank_200` | 0.00599 | 0.0000 |
| 9 | `ma_geometry__dist_lag1` | 0.00438 | 0.0000 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00405 | 0.0000 |
| 11 | `ma_cross_context__cusum_align_f_s` | 0.00400 | 0.0382 |
| 12 | `ma_cross_context__di_agree_dir` | 0.00280 | 0.0385 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00270 | 0.0329 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag1` | 3.09 ✅ |
| `ma_cross_context__adx_rank_200` | 2.57 ✅ |
| `ma_cross_context__vol_x_adx` | 2.57 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.54 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.66 ✅ |
| `ma_geometry__upper_wick` | 1.25 ✅ |
| `ma_cross_context__dist_low_m1` | 1.20 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.19 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.19 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.13 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.11 ✅ |
| `ma_cross_context__di_agree_dir` | 1.04 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01162, top_mi=0.0546, max_vif=3.09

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
