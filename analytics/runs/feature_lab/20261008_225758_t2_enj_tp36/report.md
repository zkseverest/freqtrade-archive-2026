# Feature Lab: t2_enj_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__upper_wick` | 0.02295 | 0.0186 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.01981 | 0.0000 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01733 | 0.0385 |
| 4 | `ma_geometry__bar_range` | 0.01248 | 0.0201 |
| 5 | `ma_cross_context__bb_width_20` | 0.01068 | 0.0163 |
| 6 | `ma_geometry__slope_long_3` | 0.00895 | 0.0583 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00633 | 0.0029 |
| 8 | `ma_geometry__dist_acc` | 0.00576 | 0.0077 |
| 9 | `ma_cross_context__adx_14` | 0.00540 | 0.0315 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00524 | 0.0006 |
| 11 | `ma_geometry_ext__curv_short_5` | 0.00423 | 0.0162 |
| 12 | `ma_geometry__dist_max_20` | 0.00404 | 0.0000 |
| 13 | `ma_geometry__body` | 0.00396 | 0.0034 |
| 14 | `ma_geometry__dist_std_20` | 0.00372 | 0.0056 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 4.44 ✅ |
| `ma_geometry__dist_max_20` | 3.14 ✅ |
| `ma_geometry__close_pos_in_bar` | 3.09 ✅ |
| `ma_geometry__slope_long_3` | 2.62 ✅ |
| `ma_cross_context__dist_high_w1` | 2.53 ✅ |
| `ma_geometry__dist_acc` | 2.20 ✅ |
| `ma_geometry__dist_std_20` | 2.16 ✅ |
| `ma_geometry__upper_wick` | 2.01 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.90 ✅ |
| `ma_cross_context__bb_width_20` | 1.66 ✅ |
| `ma_cross_context__vol_rank_200` | 1.48 ✅ |
| `ma_cross_context__adx_14` | 1.48 ✅ |
| `ma_geometry__bar_range` | 1.39 ✅ |
| `ma_cross_context__adx_slope_5` | 1.35 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02295, top_mi=0.0583, max_vif=4.44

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
