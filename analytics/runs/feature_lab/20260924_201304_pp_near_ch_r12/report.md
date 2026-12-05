# Feature Lab: pp_near_ch_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.02043 | 0.0311 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.01673 | 0.0407 |
| 3 | `ma_cross_context__dist_low_w2` | 0.01242 | 0.1030 |
| 4 | `ma_cross_context__range_w1` | 0.00995 | 0.0453 |
| 5 | `ma_geometry__close_pos_in_bar` | 0.00878 | 0.0282 |
| 6 | `ma_geometry__upper_wick` | 0.00795 | 0.0129 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00698 | 0.0348 |
| 8 | `ma_cross_context__cusum_net_s` | 0.00685 | 0.0342 |
| 9 | `ma_cross_context__adx_slope_5` | 0.00511 | 0.0092 |
| 10 | `ma_cross_context__cusum_fill_pos_f` | 0.00471 | 0.0430 |
| 11 | `ma_geometry__dist_max_20` | 0.00394 | 0.0017 |
| 12 | `ma_cross_context__bars_since_high_w1` | 0.00393 | 0.0367 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00383 | 0.0062 |
| 14 | `ma_cross_context__cusum_flips_96` | 0.00343 | 0.0211 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.33 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 3.87 ✅ |
| `ma_geometry__dist_max_20` | 2.19 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.88 ✅ |
| `ma_cross_context__range_w1` | 1.81 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.75 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.71 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.64 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.54 ✅ |
| `ma_cross_context__dist_low_w2` | 1.50 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.35 ✅ |
| `ma_cross_context__adx_slope_5` | 1.22 ✅ |
| `ma_geometry__upper_wick` | 1.13 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02043, top_mi=0.1030, max_vif=4.33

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
