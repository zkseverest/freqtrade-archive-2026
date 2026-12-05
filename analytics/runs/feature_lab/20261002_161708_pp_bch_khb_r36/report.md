# Feature Lab: pp_bch_khb_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__upper_wick` | 0.01982 | 0.0000 |
| 2 | `ma_cross_context__adx_14` | 0.01823 | 0.0857 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.01658 | 0.0077 |
| 4 | `ma_cross_context__dist_low_m1` | 0.00927 | 0.0530 |
| 5 | `ma_geometry_ext__px_vs_xlong` | 0.00530 | 0.0188 |
| 6 | `ma_cross_context__di_minus` | 0.00527 | 0.0032 |
| 7 | `ma_geometry_ext__curv_short_5` | 0.00511 | 0.0349 |
| 8 | `ma_cross_context__bb_width_20` | 0.00486 | 0.1489 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00476 | 0.0324 |
| 10 | `ma_geometry__dist_lag5` | 0.00390 | 0.0000 |
| 11 | `ma_cross_context__adx_28` | 0.00382 | 0.0103 |
| 12 | `ma_cross_context__rvol_ratio_10_50` | 0.00362 | 0.0311 |
| 13 | `ma_cross_context__gap_high_w1_m1` | 0.00356 | 0.0239 |
| 14 | `ma_geometry__lower_wick` | 0.00317 | 0.0066 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 5.21 ⚠️ |
| `ma_cross_context__di_minus` | 4.46 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 4.15 ✅ |
| `ma_cross_context__range_m1_over_w1` | 3.88 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.15 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 3.11 ✅ |
| `ma_cross_context__adx_14` | 2.62 ✅ |
| `ma_cross_context__adx_28` | 2.51 ✅ |
| `ma_cross_context__dist_low_m1` | 2.23 ✅ |
| `ma_cross_context__bb_width_20` | 1.82 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.58 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.22 ✅ |
| `ma_geometry__lower_wick` | 1.20 ✅ |
| `ma_geometry__upper_wick` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01982, top_mi=0.1489, max_vif=5.21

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

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
