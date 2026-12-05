# Feature Lab: xlm_fc_smoke

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 3.0}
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
| 1 | `ma_geometry__run_len_share` | 0.04758 | 0.2108 |
| 2 | `ma_geometry__slope_long_r2_20` | 0.04179 | 0.0391 |
| 3 | `ma_geometry_ext__bars_to_cross_est` | 0.02243 | 0.1449 |
| 4 | `ma_geometry__dist_pct_rank_200` | 0.01125 | 0.0428 |
| 5 | `ma_cross_context__cusum_rate_96` | 0.00482 | 0.0147 |
| 6 | `ma_geometry__n_cross_50` | 0.00106 | 0.0302 |
| 7 | `ma_cross_context__pos_in_m1` | 0.00099 | 0.0241 |
| 8 | `ma_cross_context__di_plus` | 0.00088 | 0.0171 |
| 9 | `ma_geometry__dist_pct` | 0.00071 | 0.0594 |
| 10 | `ma_cross_context__adx_rank_200` | 0.00051 | 0.0130 |
| 11 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00042 | 0.0578 |
| 12 | `ma_cross_context__squeeze_age` | 0.00031 | 0.0312 |
| 13 | `ma_cross_context__parkinson_20` | 0.00022 | 0.0085 |
| 14 | `ma_geometry__upper_wick` | 0.00021 | 0.0028 |
| 15 | `ma_geometry__dist_min_20` | 0.00021 | 0.0236 |
| 16 | `ma_geometry_ext__ribbon_width` | 0.00016 | 0.0053 |
| 17 | `ma_geometry_ext__slope_short_std_20` | 0.00006 | 0.0114 |
| 18 | `ma_cross_context__vol_rank_200` | 0.00005 | 0.0163 |
| 19 | `ma_cross_context__cusum_last_sign_s` | 0.00003 | 0.0162 |
| 20 | `ma_geometry_ext__px_vs_xlong` | 0.00001 | 0.0076 |
| 21 | `ma_cross_context__cusum_align_f_s` | 0.00000 | 0.0149 |
| 22 | `ma_cross_context__vol_x_adx` | 0.00000 | 0.0004 |
| 23 | `ma_geometry__slope_short_r2_10` | 0.00000 | 0.0000 |
| 24 | `ma_geometry__bar_above_short` | 0.00000 | 0.0064 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 7.41 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 6.99 ⚠️ |
| `ma_cross_context__adx_rank_200` | 6.85 ⚠️ |
| `ma_cross_context__di_plus` | 6.60 ⚠️ |
| `ma_geometry__dist_min_20` | 6.02 ⚠️ |
| `ma_cross_context__vol_rank_200` | 4.58 ✅ |
| `ma_geometry__dist_pct_rank_200` | 4.50 ✅ |
| `ma_geometry__dist_pct` | 3.87 ✅ |
| `ma_cross_context__pos_in_m1` | 3.09 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.56 ✅ |
| `ma_geometry__bar_above_short` | 2.06 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.92 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.87 ✅ |
| `ma_cross_context__parkinson_20` | 1.81 ✅ |
| `ma_geometry__n_cross_50` | 1.74 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.71 ✅ |
| `ma_cross_context__squeeze_age` | 1.50 ✅ |
| `ma_geometry__run_len_share` | 1.45 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.45 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.30 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.22 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.12 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=24, top_perm=0.04758, top_mi=0.2108, max_vif=7.41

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

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)

![joint_ma_geometry_run_len_share](plots/joint_ma_geometry_run_len_share.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
