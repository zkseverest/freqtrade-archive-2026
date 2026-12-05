# Feature Lab: pp_dot_khb_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_minus` | 0.03489 | 0.0712 |
| 2 | `ma_cross_context__adx_slope_5` | 0.01848 | 0.0366 |
| 3 | `ma_cross_context__range_m1_over_w1` | 0.01330 | 0.0529 |
| 4 | `ma_cross_context__bb_width_20` | 0.01296 | 0.1398 |
| 5 | `ma_cross_context__dist_low_m1` | 0.01197 | 0.0851 |
| 6 | `ma_geometry__bar_range` | 0.00635 | 0.0082 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00631 | 0.0283 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00602 | 0.0554 |
| 9 | `ma_cross_context__adx_28` | 0.00496 | 0.0603 |
| 10 | `ma_geometry__upper_wick` | 0.00459 | 0.0180 |
| 11 | `ma_cross_context__adx_change_1` | 0.00423 | 0.0303 |
| 12 | `ma_geometry_ext__dist_reg_slope_10` | 0.00285 | 0.0186 |
| 13 | `ma_geometry_ext__px_above_short_frac_20` | 0.00086 | 0.0491 |
| 14 | `ma_cross_context__di_agree_dir` | 0.00052 | 0.0093 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__dist_reg_slope_10` | 4.73 ✅ |
| `ma_cross_context__di_minus` | 4.36 ✅ |
| `ma_cross_context__adx_change_1` | 4.09 ✅ |
| `ma_cross_context__adx_slope_5` | 3.13 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 2.57 ✅ |
| `ma_geometry__bar_range` | 2.38 ✅ |
| `ma_cross_context__dist_low_m1` | 1.99 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.77 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.74 ✅ |
| `ma_cross_context__bb_width_20` | 1.66 ✅ |
| `ma_cross_context__adx_28` | 1.52 ✅ |
| `ma_cross_context__cusum_net_s` | 1.47 ✅ |
| `ma_cross_context__di_agree_dir` | 1.27 ✅ |
| `ma_geometry__upper_wick` | 1.26 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03489, top_mi=0.1398, max_vif=4.73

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

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)
