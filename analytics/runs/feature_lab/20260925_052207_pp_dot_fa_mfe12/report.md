# Feature Lab: pp_dot_fa_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.00753 | 0.0263 |
| 2 | `ma_cross_context__adx_14` | 0.00704 | 0.0155 |
| 3 | `ma_geometry__dist_pct` | 0.00483 | 0.0000 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.00427 | 0.0398 |
| 5 | `ma_geometry_ext__px_above_long_frac_50` | 0.00417 | 0.0196 |
| 6 | `ma_cross_context__bars_since_low_w1` | 0.00386 | 0.0106 |
| 7 | `ma_geometry_ext__curv_long_10` | 0.00302 | 0.0174 |
| 8 | `ma_geometry__slope_long_r2_20` | 0.00301 | 0.0116 |
| 9 | `ma_geometry__upper_wick` | 0.00275 | 0.0431 |
| 10 | `ma_geometry_ext__ribbon_order` | 0.00263 | 0.0346 |
| 11 | `ma_geometry_ext__dist_reg_slope_10` | 0.00214 | 0.0279 |
| 12 | `ma_geometry_ext__px_vs_xlong` | 0.00211 | 0.0061 |
| 13 | `ma_geometry__bar_range` | 0.00158 | 0.0108 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00146 | 0.0038 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 6.57 ⚠️ |
| `ma_geometry__dist_pct` | 3.15 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.94 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.92 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.29 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 2.11 ✅ |
| `ma_cross_context__dist_low_w1` | 2.08 ✅ |
| `ma_cross_context__bars_since_low_w1` | 2.07 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.53 ✅ |
| `ma_cross_context__adx_14` | 1.38 ✅ |
| `ma_geometry__upper_wick` | 1.35 ✅ |
| `ma_geometry__bar_range` | 1.13 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.13 ✅ |
| `ma_cross_context__parkinson_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00753, top_mi=0.0431, max_vif=6.57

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist_pct](plots/joint_ma_geometry_dist_pct.png)
