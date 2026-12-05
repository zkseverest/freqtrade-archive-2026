# Feature Lab: pp_hbar_ch_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 20, 'long': 100, 'kind': 'ema'}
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
| 1 | `ma_cross_context__adx_rank_200` | 0.01802 | 0.0392 |
| 2 | `ma_geometry__dist_max_20` | 0.01357 | 0.0341 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.00916 | 0.0483 |
| 4 | `ma_cross_context__gap_high_w1_m1` | 0.00753 | 0.0408 |
| 5 | `ma_geometry__dist_lag1` | 0.00566 | 0.0018 |
| 6 | `ma_geometry__slope_short_r2_10` | 0.00544 | 0.0000 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00411 | 0.0340 |
| 8 | `ma_geometry__body` | 0.00255 | 0.0000 |
| 9 | `ma_cross_context__dist_high_w1` | 0.00208 | 0.0209 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00182 | 0.0078 |
| 11 | `ma_cross_context__cusum_rate_96` | 0.00167 | 0.0154 |
| 12 | `ma_geometry_ext__slope_short_std_20` | 0.00115 | 0.0000 |
| 13 | `ma_cross_context__cusum_last_sign_s` | 0.00081 | 0.1091 |
| 14 | `ma_cross_context__break_w1_x_dir` | 0.00023 | 0.0087 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 4.79 ✅ |
| `ma_geometry__dist_max_20` | 3.92 ✅ |
| `ma_geometry__dist_lag1` | 2.57 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 2.13 ✅ |
| `ma_cross_context__adx_rank_200` | 1.81 ✅ |
| `ma_geometry__body` | 1.72 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.59 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.32 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.25 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.21 ✅ |
| `ma_cross_context__break_w1_x_dir` | 1.12 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.10 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01802, top_mi=0.1091, max_vif=4.79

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_adx_rank_200](plots/joint_ma_cross_context_adx_rank_200.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
