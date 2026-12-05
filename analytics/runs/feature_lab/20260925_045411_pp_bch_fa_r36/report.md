# Feature Lab: pp_bch_fa_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01857 | 0.7760 |
| 2 | `ma_cross_context__dist_high_m1` | 0.00955 | 0.0698 |
| 3 | `ma_geometry__dist_pct` | 0.00805 | 0.0914 |
| 4 | `ma_geometry__lower_wick` | 0.00554 | 0.0108 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00506 | 0.1121 |
| 6 | `ma_geometry__dist_lag1` | 0.00505 | 0.0209 |
| 7 | `ma_geometry__dist_max_20` | 0.00374 | 0.0296 |
| 8 | `ma_geometry__slope_short_10` | 0.00368 | 0.0101 |
| 9 | `ma_cross_context__range_w1` | 0.00314 | 0.0260 |
| 10 | `ma_cross_context__adx_14` | 0.00238 | 0.0124 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00217 | 0.0185 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00217 | 0.0281 |
| 13 | `ma_geometry_ext__px_above_long_frac_50` | 0.00207 | 0.0222 |
| 14 | `ma_cross_context__squeeze_age` | 0.00203 | 0.0870 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__range_m1_over_w1` | 3.53 ✅ |
| `ma_cross_context__dist_high_m1` | 2.99 ✅ |
| `ma_cross_context__range_w1` | 2.25 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 1.80 ✅ |
| `ma_geometry__dist_lag1` | 1.77 ✅ |
| `ma_cross_context__adx_14` | 1.60 ✅ |
| `ma_geometry__dist_pct` | 1.48 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.45 ✅ |
| `ma_geometry__dist_max_20` | 1.37 ✅ |
| `ma_cross_context__parkinson_20` | 1.27 ✅ |
| `ma_cross_context__squeeze_age` | 1.25 ✅ |
| `ma_geometry__slope_short_10` | 1.19 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.13 ✅ |
| `ma_geometry__lower_wick` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01857, top_mi=0.7760, max_vif=3.53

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

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist_pct](plots/joint_ma_geometry_dist_pct.png)
