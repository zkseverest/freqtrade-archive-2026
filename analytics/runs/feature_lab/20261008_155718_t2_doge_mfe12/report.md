# Feature Lab: t2_doge_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01830 | 0.0435 |
| 2 | `ma_cross_context__adx_14` | 0.01485 | 0.0005 |
| 3 | `ma_geometry_ext__xlong_slope_20` | 0.00680 | 0.0357 |
| 4 | `ma_geometry_ext__slope_rank_short_100` | 0.00611 | 0.0000 |
| 5 | `ma_geometry__approach_gap` | 0.00587 | 0.0333 |
| 6 | `ma_geometry__lower_wick` | 0.00445 | 0.0325 |
| 7 | `ma_cross_context__adx_change_1` | 0.00360 | 0.0077 |
| 8 | `ma_cross_context__dist_low_m1` | 0.00323 | 0.0139 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00293 | 0.0336 |
| 10 | `ma_cross_context__vol_x_adx` | 0.00283 | 0.0302 |
| 11 | `ma_geometry__n_cross_100` | 0.00263 | 0.0626 |
| 12 | `ma_geometry_ext__curv_short_5` | 0.00247 | 0.0655 |
| 13 | `ma_cross_context__bars_since_high_w1` | 0.00242 | 0.0101 |
| 14 | `ma_geometry__body_to_range` | 0.00240 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 5.39 ⚠️ |
| `ma_geometry_ext__curv_short_5` | 3.93 ✅ |
| `ma_cross_context__vol_x_adx` | 3.81 ✅ |
| `ma_cross_context__vol_rank_200` | 2.75 ✅ |
| `ma_cross_context__adx_14` | 2.38 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.00 ✅ |
| `ma_cross_context__bb_width_20` | 1.60 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.46 ✅ |
| `ma_cross_context__adx_change_1` | 1.44 ✅ |
| `ma_geometry__lower_wick` | 1.34 ✅ |
| `ma_cross_context__dist_low_m1` | 1.30 ✅ |
| `ma_geometry__body_to_range` | 1.19 ✅ |
| `ma_geometry__n_cross_100` | 1.17 ✅ |
| `ma_geometry__approach_gap` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01830, top_mi=0.0655, max_vif=5.39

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_geometry_ext_xlong_slope_20](plots/joint_ma_geometry_ext_xlong_slope_20.png)
