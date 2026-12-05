# Feature Lab: t2_egld_r96

**Target:** `ma_cross_outcome` {'horizon': 96, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_fill_pos_s` | 0.02007 | 0.0412 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.01081 | 0.0028 |
| 3 | `ma_geometry__dist_min_20` | 0.00704 | 0.0295 |
| 4 | `ma_cross_context__di_minus` | 0.00683 | 0.0237 |
| 5 | `ma_cross_context__cusum_bars_since_s` | 0.00416 | 0.0379 |
| 6 | `ma_cross_context__atr_change_10` | 0.00389 | 0.0075 |
| 7 | `ma_geometry__n_cross_100` | 0.00385 | 0.0374 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00382 | 0.1136 |
| 9 | `ma_geometry_ext__curv_short_5` | 0.00371 | 0.0032 |
| 10 | `ma_cross_context__range_m1_over_w1` | 0.00369 | 0.0139 |
| 11 | `ma_geometry__dist_z_50` | 0.00333 | 0.0261 |
| 12 | `ma_cross_context__cusum_rate_96` | 0.00270 | 0.0348 |
| 13 | `ma_cross_context__adx_slope_5` | 0.00252 | 0.0281 |
| 14 | `ma_geometry__slope_short_10` | 0.00196 | 0.0304 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 3.12 ✅ |
| `ma_geometry__slope_short_10` | 2.81 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.09 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 2.06 ✅ |
| `ma_cross_context__di_minus` | 1.92 ✅ |
| `ma_geometry__dist_z_50` | 1.90 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.76 ✅ |
| `ma_cross_context__vol_x_adx` | 1.58 ✅ |
| `ma_cross_context__adx_slope_5` | 1.55 ✅ |
| `ma_cross_context__atr_change_10` | 1.55 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.43 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.24 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.20 ✅ |
| `ma_geometry__n_cross_100` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02007, top_mi=0.1136, max_vif=3.12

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

![joint_ma_geometry_dist_min_20](plots/joint_ma_geometry_dist_min_20.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
