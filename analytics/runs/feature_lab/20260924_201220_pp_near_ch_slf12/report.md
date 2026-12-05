# Feature Lab: pp_near_ch_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_cross_context__dist_low_w2` | 0.03312 | 0.0607 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.02192 | 0.0005 |
| 3 | `ma_geometry__dist_pct_rank_200` | 0.01152 | 0.0223 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.00814 | 0.0111 |
| 5 | `ma_cross_context__range_w1` | 0.00795 | 0.0125 |
| 6 | `ma_cross_context__range_m1_over_w1` | 0.00719 | 0.0284 |
| 7 | `ma_geometry_ext__short_vs_mid` | 0.00583 | 0.0191 |
| 8 | `ma_geometry_ext__px_vs_xlong` | 0.00458 | 0.0007 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00428 | 0.0000 |
| 10 | `ma_geometry_ext__curv_long_10` | 0.00427 | 0.0263 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00418 | 0.0210 |
| 12 | `ma_cross_context__adx_fast_slow` | 0.00404 | 0.0039 |
| 13 | `ma_geometry__n_cross_100` | 0.00379 | 0.0774 |
| 14 | `ma_geometry__dist_max_20` | 0.00339 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 7.63 ⚠️ |
| `ma_geometry__dist_max_20` | 5.33 ⚠️ |
| `ma_geometry_ext__curv_long_10` | 5.18 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 4.43 ✅ |
| `ma_cross_context__range_w1` | 2.83 ✅ |
| `ma_cross_context__dist_low_w2` | 2.69 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.07 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.85 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.57 ✅ |
| `ma_cross_context__vol_x_adx` | 1.42 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.38 ✅ |
| `ma_geometry__n_cross_100` | 1.31 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.25 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.22 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03312, top_mi=0.0774, max_vif=7.63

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
