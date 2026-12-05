# Feature Lab: pp_bch_fa_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'margin', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.03802 | 0.0459 |
| 2 | `ma_cross_context__dist_low_w1` | 0.00657 | 0.0244 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.00575 | 0.0570 |
| 4 | `ma_geometry_ext__px_vs_xlong` | 0.00465 | 0.0348 |
| 5 | `ma_geometry__dist_lag3` | 0.00442 | 0.0067 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00354 | 0.0056 |
| 7 | `ma_geometry__dist_lag1` | 0.00351 | 0.0000 |
| 8 | `ma_cross_context__atr_change_10` | 0.00315 | 0.0182 |
| 9 | `ma_geometry_ext__curv_long_10` | 0.00315 | 0.0353 |
| 10 | `ma_geometry__dist_pct` | 0.00308 | 0.0245 |
| 11 | `ma_cross_context__range_w1` | 0.00286 | 0.0549 |
| 12 | `ma_geometry__bar_above_long` | 0.00277 | 0.0000 |
| 13 | `ma_cross_context__vol_x_adx` | 0.00265 | 0.0197 |
| 14 | `ma_cross_context__dist_high_m1` | 0.00236 | 0.0034 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag3` | 9.49 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 6.38 ⚠️ |
| `ma_cross_context__dist_low_w1` | 5.60 ⚠️ |
| `ma_geometry__dist_lag1` | 4.81 ✅ |
| `ma_cross_context__range_w1` | 4.10 ✅ |
| `ma_geometry__bar_above_long` | 3.77 ✅ |
| `ma_geometry__dist_pct` | 3.22 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.77 ✅ |
| `ma_cross_context__vol_x_adx` | 2.26 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.01 ✅ |
| `ma_cross_context__parkinson_20` | 1.63 ✅ |
| `ma_cross_context__atr_change_10` | 1.50 ✅ |
| `ma_cross_context__dist_high_m1` | 1.32 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03802, top_mi=0.0570, max_vif=9.49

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

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
