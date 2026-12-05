# Feature Lab: zec2h_e520_own_h12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 3.0, 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **18**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_plus` | 0.00888 | 0.0243 |
| 2 | `ma_geometry_ext__dist_curv_10` | 0.00494 | 0.0169 |
| 3 | `ma_cross_context__dist_high_w1` | 0.00428 | 0.0151 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00400 | 0.0128 |
| 5 | `ma_geometry__px_vs_long_pct` | 0.00365 | 0.0212 |
| 6 | `ma_cross_context__cusum_fill_pos_s` | 0.00227 | 0.0428 |
| 7 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00208 | 0.0158 |
| 8 | `ma_cross_context__bars_since_high_w1` | 0.00184 | 0.0104 |
| 9 | `ma_cross_context__pos_in_w1` | 0.00180 | 0.0096 |
| 10 | `ma_cross_context__parkinson_20` | 0.00154 | 0.1137 |
| 11 | `ma_cross_context__dist_low_w1` | 0.00093 | 0.0442 |
| 12 | `ma_cross_context__cusum_net_s` | 0.00085 | 0.0303 |
| 13 | `ma_cross_context__cusum_flips_96` | 0.00079 | 0.0127 |
| 14 | `ma_geometry_ext__px_vs_xlong` | 0.00068 | 0.0401 |
| 15 | `ma_cross_context__expansion_age` | 0.00067 | 0.0151 |
| 16 | `ma_geometry__dist_lag1` | 0.00064 | 0.0106 |
| 17 | `ma_geometry__prev_state_len` | 0.00008 | 0.0051 |
| 18 | `ma_geometry__slope_agree` | 0.00001 | 0.0135 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 8.82 ⚠️ |
| `ma_cross_context__cusum_net_s` | 6.64 ⚠️ |
| `ma_cross_context__cusum_fill_pos_s` | 5.50 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 5.08 ⚠️ |
| `ma_cross_context__dist_high_w1` | 4.84 ✅ |
| `ma_geometry_ext__dist_curv_10` | 4.16 ✅ |
| `ma_cross_context__dist_low_w1` | 4.00 ✅ |
| `ma_geometry__px_vs_long_pct` | 3.83 ✅ |
| `ma_geometry__dist_lag1` | 2.99 ✅ |
| `ma_cross_context__di_plus` | 1.78 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.77 ✅ |
| `ma_geometry__prev_state_len` | 1.59 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.53 ✅ |
| `ma_cross_context__adx_slope_5` | 1.29 ✅ |
| `ma_cross_context__expansion_age` | 1.29 ✅ |
| `ma_cross_context__parkinson_20` | 1.24 ✅ |
| `ma_geometry__slope_agree` | 1.07 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=18, top_perm=0.00888, top_mi=0.1137, max_vif=8.82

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_geometry_ext_dist_curv_10](plots/joint_ma_geometry_ext_dist_curv_10.png)
