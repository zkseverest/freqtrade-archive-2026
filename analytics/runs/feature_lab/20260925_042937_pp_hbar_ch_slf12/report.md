# Feature Lab: pp_hbar_ch_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_slope_5` | 0.01876 | 0.0000 |
| 2 | `ma_cross_context__pos_in_m1` | 0.01800 | 0.0212 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.01213 | 0.0350 |
| 4 | `ma_geometry__bar_range` | 0.01173 | 0.0360 |
| 5 | `ma_cross_context__cusum_fill_neg_f` | 0.00813 | 0.0016 |
| 6 | `ma_cross_context__cusum_net_s` | 0.00648 | 0.0477 |
| 7 | `ma_geometry__dist_std_20` | 0.00475 | 0.0389 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00405 | 0.0345 |
| 9 | `ma_geometry__body_to_range` | 0.00369 | 0.0947 |
| 10 | `ma_geometry__approach_gap` | 0.00362 | 0.0000 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00233 | 0.0066 |
| 12 | `ma_geometry__dist_lag5` | 0.00125 | 0.0000 |
| 13 | `ma_geometry__dist_lag1` | 0.00123 | 0.0077 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00095 | 0.0171 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 4.61 ✅ |
| `ma_cross_context__dist_low_w1` | 4.26 ✅ |
| `ma_geometry__dist_lag1` | 3.60 ✅ |
| `ma_cross_context__cusum_net_s` | 2.00 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.63 ✅ |
| `ma_geometry__dist_std_20` | 1.57 ✅ |
| `ma_cross_context__adx_slope_5` | 1.46 ✅ |
| `ma_cross_context__pos_in_m1` | 1.39 ✅ |
| `ma_geometry__bar_range` | 1.32 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.32 ✅ |
| `ma_geometry__approach_gap` | 1.23 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.21 ✅ |
| `ma_geometry__body_to_range` | 1.19 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01876, top_mi=0.0947, max_vif=4.61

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)
