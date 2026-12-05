# Feature Lab: t3_xrp_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.08527 | 0.0231 |
| 2 | `ma_cross_context__atr_change_10` | 0.04600 | 0.0619 |
| 3 | `ma_cross_context__atr_ratio_7_28` | 0.01340 | 0.0145 |
| 4 | `ma_cross_context__range_m1_over_w1` | 0.01006 | 0.0424 |
| 5 | `ma_geometry_ext__xlong_slope_20` | 0.00946 | 0.0308 |
| 6 | `ma_cross_context__pos_in_w2` | 0.00783 | 0.0097 |
| 7 | `ma_geometry_ext__px_vs_xlong` | 0.00651 | 0.0000 |
| 8 | `ma_geometry__dist` | 0.00617 | 0.0105 |
| 9 | `ma_cross_context__range_w1` | 0.00599 | 0.0340 |
| 10 | `ma_geometry__efficiency_20` | 0.00441 | 0.0056 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00413 | 0.0000 |
| 12 | `ma_geometry__dist_acc` | 0.00398 | 0.0000 |
| 13 | `ma_cross_context__cusum_align_f_s` | 0.00347 | 0.0076 |
| 14 | `ma_cross_context__bb_width_20` | 0.00344 | 0.0290 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.88 ✅ |
| `ma_cross_context__parkinson_20` | 4.81 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 3.53 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.40 ✅ |
| `ma_cross_context__atr_change_10` | 3.19 ✅ |
| `ma_cross_context__pos_in_w2` | 3.18 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.33 ✅ |
| `ma_cross_context__range_w1` | 1.66 ✅ |
| `ma_geometry__dist` | 1.58 ✅ |
| `ma_geometry__dist_acc` | 1.49 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.43 ✅ |
| `ma_geometry__efficiency_20` | 1.16 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.15 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.08527, top_mi=0.0619, max_vif=4.88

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
