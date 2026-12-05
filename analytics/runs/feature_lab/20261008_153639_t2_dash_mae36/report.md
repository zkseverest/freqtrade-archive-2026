# Feature Lab: t2_dash_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__efficiency_20` | 0.02384 | 0.0623 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.01068 | 0.0283 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.01062 | 0.0000 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00879 | 0.0094 |
| 5 | `ma_cross_context__pos_in_m1` | 0.00768 | 0.0467 |
| 6 | `ma_cross_context__gap_low_w1_m1` | 0.00571 | 0.0114 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00516 | 0.0000 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00498 | 0.0097 |
| 9 | `ma_geometry__bar_range` | 0.00429 | 0.0000 |
| 10 | `ma_geometry__slope_long_r2_20` | 0.00392 | 0.0240 |
| 11 | `ma_cross_context__bars_since_low_w1` | 0.00387 | 0.0235 |
| 12 | `ma_geometry_ext__px_vs_xlong` | 0.00377 | 0.0000 |
| 13 | `ma_geometry__dist_lag1` | 0.00374 | 0.0000 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00368 | 0.0516 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 3.60 ✅ |
| `ma_cross_context__pos_in_m1` | 3.50 ✅ |
| `ma_geometry__dist_lag1` | 2.35 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 2.11 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.57 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.52 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.44 ✅ |
| `ma_cross_context__adx_slope_5` | 1.41 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.36 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.35 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.26 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.22 ✅ |
| `ma_geometry__efficiency_20` | 1.21 ✅ |
| `ma_geometry__bar_range` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02384, top_mi=0.0623, max_vif=3.60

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
