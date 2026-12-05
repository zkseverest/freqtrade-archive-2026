# Feature Lab: fn3_FIL_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'short': 10, 'long': 50, 'kind': 'wma', 'tp_mult': 5.0}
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
| 1 | `ma_cross_context__cusum_align_f_s` | 0.01086 | 0.0289 |
| 2 | `ma_geometry__lower_wick` | 0.00912 | 0.0000 |
| 3 | `ma_geometry__body` | 0.00611 | 0.0100 |
| 4 | `ma_geometry__slope_long_5` | 0.00524 | 0.0000 |
| 5 | `ma_geometry__slope_long_3` | 0.00517 | 0.0000 |
| 6 | `ma_geometry__bar_range` | 0.00472 | 0.0044 |
| 7 | `ma_cross_context__cusum_bars_since_s` | 0.00442 | 0.0072 |
| 8 | `ma_cross_context__dist_low_m1` | 0.00358 | 0.0278 |
| 9 | `ma_geometry__body_to_range` | 0.00263 | 0.0000 |
| 10 | `ma_cross_context__parkinson_20` | 0.00247 | 0.0106 |
| 11 | `ma_geometry__dist_std_20` | 0.00236 | 0.0203 |
| 12 | `ma_geometry__slope_short_streak` | 0.00146 | 0.0000 |
| 13 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00136 | 0.0000 |
| 14 | `ma_geometry_ext__xlong_slope_20` | 0.00136 | 0.0122 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_5` | 7.28 ⚠️ |
| `ma_geometry__slope_long_3` | 5.91 ⚠️ |
| `ma_geometry__bar_range` | 2.61 ✅ |
| `ma_geometry__lower_wick` | 2.57 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.39 ✅ |
| `ma_geometry__body_to_range` | 1.78 ✅ |
| `ma_geometry__slope_short_streak` | 1.69 ✅ |
| `ma_geometry__body` | 1.55 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.49 ✅ |
| `ma_cross_context__dist_low_m1` | 1.34 ✅ |
| `ma_geometry__dist_std_20` | 1.19 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.18 ✅ |
| `ma_cross_context__parkinson_20` | 1.13 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01086, top_mi=0.0289, max_vif=7.28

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

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
