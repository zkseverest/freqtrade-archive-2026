# Feature Lab: t3_link_slf18_w24

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 3.0, 'short': 10, 'long': 40, 'kind': 'sma'}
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
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.04939 | 0.0239 |
| 2 | `ma_cross_context__cusum_align_f_s` | 0.01981 | 0.0103 |
| 3 | `ma_cross_context__pos_in_m1` | 0.01214 | 0.0013 |
| 4 | `ma_geometry_ext__slope_short_std_20` | 0.01187 | 0.0112 |
| 5 | `ma_cross_context__adx_change_1` | 0.01069 | 0.0065 |
| 6 | `ma_cross_context__gap_low_w1_m1` | 0.01005 | 0.0290 |
| 7 | `ma_cross_context__bb_width_20` | 0.00859 | 0.0129 |
| 8 | `ma_geometry__upper_wick` | 0.00855 | 0.0000 |
| 9 | `ma_geometry__bar_above_long` | 0.00799 | 0.0000 |
| 10 | `ma_geometry__slope_short_r2_10` | 0.00701 | 0.0121 |
| 11 | `ma_cross_context__cusum_rate_96` | 0.00538 | 0.0379 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00482 | 0.0103 |
| 13 | `ma_cross_context__cusum_fill_pos_f` | 0.00430 | 0.0100 |
| 14 | `ma_cross_context__dist_high_w2` | 0.00353 | 0.0093 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 4.17 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 3.95 ✅ |
| `ma_cross_context__dist_high_w2` | 3.44 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.75 ✅ |
| `ma_geometry__bar_above_long` | 1.77 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.58 ✅ |
| `ma_cross_context__bb_width_20` | 1.56 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.42 ✅ |
| `ma_cross_context__adx_change_1` | 1.34 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.25 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.22 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.18 ✅ |
| `ma_geometry__upper_wick` | 1.13 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04939, top_mi=0.0379, max_vif=4.17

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_pos_in_m1](plots/joint_ma_cross_context_pos_in_m1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
