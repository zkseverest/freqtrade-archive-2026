# Feature Lab: t2_enj_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.02639 | 0.0434 |
| 2 | `ma_geometry_ext__slope_short_std_20` | 0.02606 | 0.0296 |
| 3 | `ma_cross_context__vol_x_adx` | 0.01393 | 0.0124 |
| 4 | `ma_geometry__dist_pct_rank_200` | 0.01198 | 0.0342 |
| 5 | `ma_geometry_ext__short_vs_mid` | 0.01134 | 0.0138 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00974 | 0.0103 |
| 7 | `ma_cross_context__adx_change_1` | 0.00924 | 0.0309 |
| 8 | `ma_geometry__slope_long_20` | 0.00589 | 0.0223 |
| 9 | `ma_geometry__slope_long_r2_20` | 0.00555 | 0.0000 |
| 10 | `ma_geometry_ext__curv_short_5` | 0.00513 | 0.0098 |
| 11 | `ma_geometry__dist_max_20` | 0.00385 | 0.0000 |
| 12 | `ma_geometry__dist_z_50` | 0.00347 | 0.0074 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00290 | 0.0200 |
| 14 | `ma_geometry__close_pos_in_bar` | 0.00267 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 4.78 ✅ |
| `ma_geometry__dist_z_50` | 4.28 ✅ |
| `ma_geometry__dist_max_20` | 4.05 ✅ |
| `ma_cross_context__vol_x_adx` | 3.67 ✅ |
| `ma_geometry_ext__short_vs_mid` | 3.43 ✅ |
| `ma_cross_context__adx_rank_200` | 3.14 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.38 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.37 ✅ |
| `ma_cross_context__dist_low_m1` | 1.32 ✅ |
| `ma_cross_context__parkinson_20` | 1.30 ✅ |
| `ma_cross_context__adx_change_1` | 1.21 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.21 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.15 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02639, top_mi=0.0434, max_vif=4.78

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
