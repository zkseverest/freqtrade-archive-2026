# Feature Lab: pp_band_fa_r12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.01117 | 0.1953 |
| 2 | `ma_cross_context__dist_low_w1` | 0.00737 | 0.0056 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00718 | 0.0170 |
| 4 | `ma_geometry_ext__dist_curv_10` | 0.00704 | 0.0190 |
| 5 | `ma_geometry__slope_short_10` | 0.00481 | 0.0468 |
| 6 | `ma_geometry_ext__slope_short_std_20` | 0.00478 | 0.0106 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00418 | 0.0261 |
| 8 | `ma_geometry_ext__xlong_slope_20` | 0.00338 | 0.0155 |
| 9 | `ma_cross_context__squeeze_age` | 0.00336 | 0.0400 |
| 10 | `ma_geometry__dist_z_50` | 0.00321 | 0.0105 |
| 11 | `ma_geometry__dist_lag1` | 0.00318 | 0.0430 |
| 12 | `ma_geometry__dist_acc` | 0.00297 | 0.0172 |
| 13 | `ma_geometry__slope_long_r2_20` | 0.00266 | 0.0288 |
| 14 | `ma_cross_context__bars_since_high_w1` | 0.00262 | 0.0154 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 4.51 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 4.48 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.52 ✅ |
| `ma_geometry__dist_lag1` | 2.73 ✅ |
| `ma_cross_context__dist_low_w2` | 2.73 ✅ |
| `ma_cross_context__dist_low_w1` | 2.37 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.94 ✅ |
| `ma_geometry__slope_short_10` | 1.54 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.53 ✅ |
| `ma_geometry__dist_acc` | 1.42 ✅ |
| `ma_cross_context__bb_width_20` | 1.37 ✅ |
| `ma_cross_context__squeeze_age` | 1.25 ✅ |
| `ma_cross_context__adx_slope_5` | 1.12 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01117, top_mi=0.1953, max_vif=4.51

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)
