# Feature Lab: xlm_fc_smoke2

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 3.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `XLM/USDT:USDT` | **TF:** `4h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **129**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **24**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__pos_in_w2` | 0.04183 | 0.1141 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.01420 | 0.0029 |
| 3 | `ma_geometry__bars_since_cross` | 0.01080 | 0.0001 |
| 4 | `ma_geometry_ext__px_vs_xlong` | 0.01002 | 0.0355 |
| 5 | `ma_geometry__slope_short_3` | 0.00752 | 0.0246 |
| 6 | `ma_geometry__slope_short_r2_10` | 0.00719 | 0.0420 |
| 7 | `ma_geometry__lower_wick` | 0.00633 | 0.0000 |
| 8 | `ma_geometry__px_vs_long_pct` | 0.00413 | 0.0229 |
| 9 | `ma_cross_context__cusum_bars_since_s` | 0.00399 | 0.0830 |
| 10 | `ma_geometry__upper_wick` | 0.00292 | 0.0524 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00274 | 0.0602 |
| 12 | `ma_cross_context__cusum_align_f_s` | 0.00270 | 0.0181 |
| 13 | `ma_cross_context__adx_change_1` | 0.00162 | 0.0234 |
| 14 | `ma_geometry__dist_z_50` | 0.00145 | 0.0162 |
| 15 | `ma_geometry__close_pos_in_bar` | 0.00128 | 0.0000 |
| 16 | `ma_geometry_ext__px_above_short_frac_20` | 0.00113 | 0.0013 |
| 17 | `ma_geometry__slope_long_r2_20` | 0.00105 | 0.0756 |
| 18 | `ma_cross_context__parkinson_20` | 0.00092 | 0.4629 |
| 19 | `ma_geometry__n_cross_50` | 0.00087 | 0.0188 |
| 20 | `ma_cross_context__cusum_net_s` | 0.00067 | 0.0003 |
| 21 | `ma_geometry__n_cross_100` | 0.00045 | 0.0297 |
| 22 | `ma_geometry__slope_agree` | 0.00045 | 0.0069 |
| 23 | `ma_geometry_ext__short_vs_mid` | 0.00024 | 0.0156 |
| 24 | `ma_geometry__bar_range` | 0.00013 | 0.0512 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 9.91 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 8.15 ⚠️ |
| `ma_geometry__dist_z_50` | 5.17 ⚠️ |
| `ma_geometry__slope_short_3` | 5.08 ⚠️ |
| `ma_geometry__px_vs_long_pct` | 3.86 ✅ |
| `ma_geometry__bars_since_cross` | 3.33 ✅ |
| `ma_geometry__n_cross_50` | 3.20 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 3.02 ✅ |
| `ma_geometry__slope_long_r2_20` | 2.48 ✅ |
| `ma_geometry__bar_range` | 2.30 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.28 ✅ |
| `ma_cross_context__cusum_net_s` | 2.25 ✅ |
| `ma_cross_context__pos_in_w2` | 2.18 ✅ |
| `ma_geometry__n_cross_100` | 2.13 ✅ |
| `ma_geometry__lower_wick` | 1.89 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.79 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.73 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.70 ✅ |
| `ma_cross_context__adx_change_1` | 1.69 ✅ |
| `ma_geometry__upper_wick` | 1.63 ✅ |
| `ma_geometry__slope_agree` | 1.60 ✅ |
| `ma_cross_context__parkinson_20` | 1.51 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.13 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.04183, top_mi=0.4629, max_vif=9.91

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

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_geometry_bars_since_cross](plots/joint_ma_geometry_bars_since_cross.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
