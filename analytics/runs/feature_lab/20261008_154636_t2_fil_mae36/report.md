# Feature Lab: t2_fil_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `FIL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.02396 | 0.0335 |
| 2 | `ma_geometry__upper_wick` | 0.01332 | 0.0191 |
| 3 | `ma_cross_context__dist_low_m1` | 0.01252 | 0.0079 |
| 4 | `ma_cross_context__vol_rank_200` | 0.01009 | 0.0372 |
| 5 | `ma_geometry_ext__bars_to_cross_est` | 0.00723 | 0.0043 |
| 6 | `ma_cross_context__cusum_align_f_s` | 0.00697 | 0.0089 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00545 | 0.0419 |
| 8 | `ma_geometry__slope_long_3` | 0.00413 | 0.0443 |
| 9 | `ma_cross_context__adx_rank_200` | 0.00370 | 0.0319 |
| 10 | `ma_cross_context__range_m1_over_w1` | 0.00338 | 0.0123 |
| 11 | `ma_geometry_ext__curv_short_5` | 0.00338 | 0.0333 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00315 | 0.0469 |
| 13 | `ma_cross_context__cusum_fill_neg_f` | 0.00307 | 0.0075 |
| 14 | `ma_cross_context__cusum_bars_since_s` | 0.00233 | 0.0251 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_3` | 3.18 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.58 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.24 ✅ |
| `ma_cross_context__dist_low_m1` | 2.16 ✅ |
| `ma_cross_context__dist_low_w2` | 2.01 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.56 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.52 ✅ |
| `ma_cross_context__vol_rank_200` | 1.37 ✅ |
| `ma_cross_context__adx_rank_200` | 1.36 ✅ |
| `ma_cross_context__adx_slope_5` | 1.29 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.21 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.15 ✅ |
| `ma_geometry__upper_wick` | 1.11 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02396, top_mi=0.0469, max_vif=3.18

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
