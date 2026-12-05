# Feature Lab: ma2h_sol_own

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 3.0, 'tp_mult': 6.0, 'short': 10, 'long': 50, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **26**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_change_1` | 0.02958 | 0.0179 |
| 2 | `ma_cross_context__parkinson_20` | 0.01584 | 0.1343 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.01515 | 0.0011 |
| 4 | `ma_cross_context__pos_in_w1` | 0.01420 | 0.0351 |
| 5 | `ma_geometry__lower_wick` | 0.00958 | 0.0041 |
| 6 | `ma_cross_context__bars_since_high_w1` | 0.00926 | 0.0356 |
| 7 | `ma_cross_context__vol_rank_200` | 0.00847 | 0.1242 |
| 8 | `ma_geometry_ext__dist_curv_10` | 0.00750 | 0.0218 |
| 9 | `ma_cross_context__vol_x_adx` | 0.00747 | 0.0402 |
| 10 | `ma_geometry_ext__atr_vs_dist` | 0.00685 | 0.0519 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00469 | 0.0000 |
| 12 | `ma_cross_context__adx_slope_5` | 0.00457 | 0.0140 |
| 13 | `ma_geometry_ext__curv_short_5` | 0.00297 | 0.0113 |
| 14 | `ma_geometry__prev_state_len` | 0.00283 | 0.0040 |
| 15 | `ma_geometry__dist` | 0.00278 | 0.0159 |
| 16 | `ma_geometry__bar_range` | 0.00220 | 0.0000 |
| 17 | `ma_geometry__dist_z_50` | 0.00217 | 0.0294 |
| 18 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00148 | 0.0112 |
| 19 | `ma_geometry__efficiency_20` | 0.00123 | 0.0000 |
| 20 | `ma_cross_context__squeeze_age` | 0.00076 | 0.0417 |
| 21 | `ma_geometry_ext__bars_to_cross_est` | 0.00069 | 0.0173 |
| 22 | `ma_cross_context__cusum_bars_since_s` | 0.00064 | 0.0522 |
| 23 | `ma_cross_context__cusum_dir_agree` | 0.00064 | 0.0011 |
| 24 | `ma_cross_context__gap_high_w1_m1` | 0.00013 | 0.0153 |
| 25 | `ma_cross_context__cusum_last_sign_f` | 0.00009 | 0.0029 |
| 26 | `ma_cross_context__cusum_rate_96` | 0.00004 | 0.0771 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 6.77 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 5.20 ⚠️ |
| `ma_geometry__dist_z_50` | 4.17 ✅ |
| `ma_geometry__dist` | 3.74 ✅ |
| `ma_cross_context__adx_change_1` | 3.50 ✅ |
| `ma_cross_context__vol_rank_200` | 3.46 ✅ |
| `ma_cross_context__cusum_last_sign_f` | 3.35 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.31 ✅ |
| `ma_geometry__prev_state_len` | 2.78 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 2.52 ✅ |
| `ma_cross_context__vol_x_adx` | 2.26 ✅ |
| `ma_geometry__bar_range` | 2.22 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.15 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 2.05 ✅ |
| `ma_cross_context__adx_slope_5` | 2.04 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.95 ✅ |
| `ma_geometry__efficiency_20` | 1.70 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.61 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.53 ✅ |
| `ma_cross_context__parkinson_20` | 1.52 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.52 ✅ |
| `ma_cross_context__squeeze_age` | 1.47 ✅ |
| `ma_geometry__lower_wick` | 1.43 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.43 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.38 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.23 ✅ |

## Decision

**MODEL_LAB** — final=26, top_perm=0.02958, top_mi=0.1343, max_vif=6.77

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
