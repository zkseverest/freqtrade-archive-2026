# Feature Lab: t2_fil_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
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
| 1 | `ma_geometry__efficiency_20` | 0.02418 | 0.0435 |
| 2 | `ma_cross_context__adx_14` | 0.01513 | 0.0412 |
| 3 | `ma_geometry_ext__dist_reg_r2_10` | 0.01441 | 0.0197 |
| 4 | `ma_geometry__slope_long_r2_20` | 0.01329 | 0.0000 |
| 5 | `ma_cross_context__parkinson_20` | 0.01063 | 0.0109 |
| 6 | `ma_cross_context__adx_change_1` | 0.01022 | 0.0257 |
| 7 | `ma_geometry__dist_pct_rank_200` | 0.00967 | 0.0001 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00932 | 0.0423 |
| 9 | `ma_cross_context__atr_change_10` | 0.00543 | 0.0122 |
| 10 | `ma_cross_context__adx_28` | 0.00479 | 0.0113 |
| 11 | `ma_cross_context__di_minus` | 0.00478 | 0.0097 |
| 12 | `ma_cross_context__bars_since_low_w1` | 0.00399 | 0.0130 |
| 13 | `ma_geometry__dist_z_50` | 0.00329 | 0.0000 |
| 14 | `ma_cross_context__cusum_align_f_s` | 0.00236 | 0.0435 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_change_1` | 3.52 ✅ |
| `ma_cross_context__adx_slope_5` | 3.22 ✅ |
| `ma_cross_context__adx_28` | 2.50 ✅ |
| `ma_cross_context__adx_14` | 2.42 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.75 ✅ |
| `ma_geometry__dist_z_50` | 1.68 ✅ |
| `ma_cross_context__di_minus` | 1.47 ✅ |
| `ma_cross_context__atr_change_10` | 1.36 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.34 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.30 ✅ |
| `ma_geometry__efficiency_20` | 1.28 ✅ |
| `ma_cross_context__parkinson_20` | 1.25 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.23 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02418, top_mi=0.0435, max_vif=3.52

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

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)
