# Feature Lab: pp_hbar_ch_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'ema'}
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
| 1 | `ma_cross_context__bb_width_rank_200` | 0.02154 | 0.0354 |
| 2 | `ma_geometry__lower_wick` | 0.01626 | 0.0336 |
| 3 | `ma_cross_context__cusum_align_f_s` | 0.01390 | 0.0540 |
| 4 | `ma_cross_context__adx_change_1` | 0.01160 | 0.0250 |
| 5 | `ma_geometry_ext__ribbon_width` | 0.01138 | 0.0553 |
| 6 | `ma_cross_context__cusum_flips_96` | 0.00843 | 0.0845 |
| 7 | `ma_cross_context__bb_width_20` | 0.00601 | 0.0863 |
| 8 | `ma_geometry__bar_range` | 0.00361 | 0.0178 |
| 9 | `ma_geometry__body_to_range` | 0.00344 | 0.0760 |
| 10 | `ma_geometry__dist_max_20` | 0.00284 | 0.0378 |
| 11 | `ma_geometry__dist_lag5` | 0.00266 | 0.0000 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00225 | 0.0000 |
| 13 | `ma_geometry_ext__xlong_slope_20` | 0.00096 | 0.0410 |
| 14 | `ma_geometry__slope_short_r2_10` | 0.00067 | 0.0506 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_max_20` | 3.26 ✅ |
| `ma_geometry__dist_lag5` | 3.00 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.46 ✅ |
| `ma_cross_context__bb_width_20` | 2.10 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.09 ✅ |
| `ma_geometry__bar_range` | 1.91 ✅ |
| `ma_geometry__lower_wick` | 1.82 ✅ |
| `ma_geometry__body_to_range` | 1.78 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.59 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.38 ✅ |
| `ma_cross_context__adx_change_1` | 1.34 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.24 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.12 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02154, top_mi=0.0863, max_vif=3.26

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
