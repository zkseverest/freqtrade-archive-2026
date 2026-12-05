# Feature Lab: t3_1inch_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_low_w2` | 0.02876 | 0.0523 |
| 2 | `ma_cross_context__dist_high_w2` | 0.01134 | 0.0054 |
| 3 | `ma_geometry_ext__px_above_short_frac_20` | 0.00835 | 0.0147 |
| 4 | `ma_cross_context__range_m1_over_w1` | 0.00650 | 0.0603 |
| 5 | `ma_geometry__upper_wick` | 0.00605 | 0.0530 |
| 6 | `ma_geometry__slope_short_r2_10` | 0.00605 | 0.0276 |
| 7 | `ma_cross_context__parkinson_20` | 0.00548 | 0.2704 |
| 8 | `ma_geometry__efficiency_20` | 0.00543 | 0.0000 |
| 9 | `ma_cross_context__dist_low_w1` | 0.00491 | 0.0367 |
| 10 | `ma_geometry_ext__ribbon_width` | 0.00349 | 0.0205 |
| 11 | `ma_geometry__slope_agree` | 0.00233 | 0.0000 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00188 | 0.0140 |
| 13 | `ma_geometry__slope_long_10` | 0.00184 | 0.0000 |
| 14 | `ma_geometry__close_pos_in_bar` | 0.00182 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w2` | 2.39 ✅ |
| `ma_cross_context__dist_low_w1` | 2.16 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.15 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.92 ✅ |
| `ma_cross_context__dist_low_w2` | 1.82 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.62 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.52 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.36 ✅ |
| `ma_geometry__slope_long_10` | 1.24 ✅ |
| `ma_geometry__upper_wick` | 1.18 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.18 ✅ |
| `ma_cross_context__parkinson_20` | 1.16 ✅ |
| `ma_geometry__efficiency_20` | 1.11 ✅ |
| `ma_geometry__slope_agree` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02876, top_mi=0.2704, max_vif=2.39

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)
