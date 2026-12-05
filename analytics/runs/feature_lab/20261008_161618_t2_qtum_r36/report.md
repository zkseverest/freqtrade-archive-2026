# Feature Lab: t2_qtum_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__lower_wick` | 0.00821 | 0.0342 |
| 2 | `ma_cross_context__cusum_align_f_s` | 0.00791 | 0.0134 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00711 | 0.0094 |
| 4 | `ma_geometry_ext__xlong_slope_20` | 0.00684 | 0.0270 |
| 5 | `ma_cross_context__adx_28` | 0.00638 | 0.0391 |
| 6 | `ma_cross_context__dist_low_w1` | 0.00619 | 0.0377 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00608 | 0.1389 |
| 8 | `ma_geometry__upper_wick` | 0.00580 | 0.0310 |
| 9 | `ma_cross_context__adx_14` | 0.00515 | 0.0370 |
| 10 | `ma_cross_context__parkinson_20` | 0.00414 | 0.8254 |
| 11 | `ma_cross_context__vol_rank_200` | 0.00330 | 0.2357 |
| 12 | `ma_cross_context__pos_in_w1` | 0.00219 | 0.0112 |
| 13 | `ma_cross_context__pos_in_m1` | 0.00177 | 0.0451 |
| 14 | `ma_cross_context__range_m1_over_w1` | 0.00131 | 0.0994 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 4.72 ✅ |
| `ma_cross_context__pos_in_w1` | 3.46 ✅ |
| `ma_cross_context__dist_low_w2` | 3.42 ✅ |
| `ma_cross_context__adx_28` | 3.28 ✅ |
| `ma_cross_context__adx_14` | 2.86 ✅ |
| `ma_cross_context__vol_rank_200` | 2.79 ✅ |
| `ma_cross_context__pos_in_m1` | 2.55 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.20 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.13 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.95 ✅ |
| `ma_cross_context__parkinson_20` | 1.58 ✅ |
| `ma_geometry__lower_wick` | 1.05 ✅ |
| `ma_geometry__upper_wick` | 1.03 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00821, top_mi=0.8254, max_vif=4.72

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
