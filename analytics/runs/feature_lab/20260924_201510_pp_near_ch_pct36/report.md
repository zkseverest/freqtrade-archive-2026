# Feature Lab: pp_near_ch_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_cross_context__bb_width_20` | 0.02717 | 0.3695 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.01950 | 0.1559 |
| 3 | `ma_geometry__bar_range` | 0.00600 | 0.0372 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00434 | 0.0497 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00339 | 0.0560 |
| 6 | `ma_cross_context__cusum_fill_pos_s` | 0.00256 | 0.0472 |
| 7 | `ma_cross_context__vol_x_adx` | 0.00235 | 0.0830 |
| 8 | `ma_geometry__body_to_range` | 0.00235 | 0.0238 |
| 9 | `ma_cross_context__adx_slope_5` | 0.00145 | 0.0248 |
| 10 | `ma_geometry__dist_lag5` | 0.00131 | 0.0158 |
| 11 | `ma_geometry_ext__ribbon_width` | 0.00129 | 0.0018 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00074 | 0.0107 |
| 13 | `ma_cross_context__cusum_last_sign_s` | 0.00044 | 0.0103 |
| 14 | `ma_geometry_ext__curv_long_10` | 0.00034 | 0.0592 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 2.77 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.18 ✅ |
| `ma_geometry__dist_lag5` | 2.04 ✅ |
| `ma_cross_context__vol_x_adx` | 2.02 ✅ |
| `ma_cross_context__bb_width_20` | 1.93 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.76 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.60 ✅ |
| `ma_geometry__bar_range` | 1.49 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.46 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.36 ✅ |
| `ma_cross_context__adx_slope_5` | 1.35 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.33 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.21 ✅ |
| `ma_geometry__body_to_range` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02717, top_mi=0.3695, max_vif=2.77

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
