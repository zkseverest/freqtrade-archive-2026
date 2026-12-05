# Feature Lab: t2_doge_slf36_w24

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__dist_reg_r2_10` | 0.01349 | 0.0025 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01123 | 0.0177 |
| 3 | `ma_geometry__efficiency_20` | 0.01047 | 0.0151 |
| 4 | `ma_cross_context__bb_width_20` | 0.00995 | 0.0173 |
| 5 | `ma_geometry__slope_short_streak` | 0.00899 | 0.0028 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00815 | 0.0375 |
| 7 | `ma_cross_context__adx_14` | 0.00736 | 0.0386 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00666 | 0.0257 |
| 9 | `ma_geometry_ext__slope_rank_short_100` | 0.00608 | 0.0046 |
| 10 | `ma_cross_context__adx_fast_slow` | 0.00526 | 0.0389 |
| 11 | `ma_cross_context__vol_rank_200` | 0.00525 | 0.0075 |
| 12 | `ma_geometry_ext__bars_to_cross_est` | 0.00413 | 0.0083 |
| 13 | `ma_geometry_ext__slope_short_std_20` | 0.00371 | 0.0002 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 3.77 ✅ |
| `ma_cross_context__vol_rank_200` | 2.65 ✅ |
| `ma_cross_context__adx_14` | 2.09 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 1.89 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.84 ✅ |
| `ma_cross_context__bb_width_20` | 1.83 ✅ |
| `ma_geometry__slope_short_streak` | 1.81 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.54 ✅ |
| `ma_cross_context__dist_low_w2` | 1.30 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.28 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.19 ✅ |
| `ma_geometry__efficiency_20` | 1.14 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01349, top_mi=0.0389, max_vif=3.77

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)
