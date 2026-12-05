# Feature Lab: t2_fil_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 10, 'long': 50, 'kind': 'wma'}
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
| 1 | `ma_cross_context__cusum_align_f_s` | 0.01560 | 0.0227 |
| 2 | `ma_cross_context__adx_fast_slow` | 0.01225 | 0.0044 |
| 3 | `ma_geometry_ext__bars_to_cross_est` | 0.00908 | 0.0080 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00818 | 0.0116 |
| 5 | `ma_geometry_ext__slope_short_std_20` | 0.00805 | 0.0079 |
| 6 | `ma_geometry__lower_wick` | 0.00676 | 0.0000 |
| 7 | `ma_geometry__body_to_range` | 0.00610 | 0.0000 |
| 8 | `ma_cross_context__vol_rank_200` | 0.00599 | 0.0049 |
| 9 | `ma_geometry__close_pos_in_bar` | 0.00583 | 0.0051 |
| 10 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00411 | 0.0000 |
| 11 | `ma_geometry__dist_std_20` | 0.00385 | 0.0228 |
| 12 | `ma_cross_context__adx_14` | 0.00383 | 0.0179 |
| 13 | `ma_geometry__slope_short_streak` | 0.00377 | 0.0000 |
| 14 | `ma_cross_context__cusum_bars_since_s` | 0.00372 | 0.0044 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_slope_5` | 1.79 ✅ |
| `ma_cross_context__adx_14` | 1.76 ✅ |
| `ma_geometry__dist_std_20` | 1.73 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.63 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.61 ✅ |
| `ma_cross_context__vol_rank_200` | 1.47 ✅ |
| `ma_geometry__slope_short_streak` | 1.33 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.28 ✅ |
| `ma_geometry__body_to_range` | 1.27 ✅ |
| `ma_geometry__lower_wick` | 1.22 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.18 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.08 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.08 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01560, top_mi=0.0228, max_vif=1.79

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)
