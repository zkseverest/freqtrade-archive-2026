# Feature Lab: t3_1000shib_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.05115 | 0.0450 |
| 2 | `ma_geometry_ext__xlong_slope_20` | 0.00823 | 0.0123 |
| 3 | `ma_cross_context__bb_width_20` | 0.00748 | 0.0984 |
| 4 | `ma_geometry_ext__atr_vs_dist` | 0.00614 | 0.0096 |
| 5 | `ma_geometry__dist` | 0.00415 | 0.0000 |
| 6 | `ma_geometry__dist_lag1` | 0.00373 | 0.0254 |
| 7 | `ma_geometry_ext__ribbon_order` | 0.00290 | 0.0295 |
| 8 | `ma_cross_context__di_plus` | 0.00257 | 0.0119 |
| 9 | `ma_cross_context__bars_since_low_w1` | 0.00238 | 0.0311 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00236 | 0.0455 |
| 11 | `ma_cross_context__range_m1_over_w1` | 0.00185 | 0.0042 |
| 12 | `ma_geometry__n_cross_100` | 0.00136 | 0.0065 |
| 13 | `ma_cross_context__cusum_align_f_s` | 0.00092 | 0.0053 |
| 14 | `ma_geometry__dist_acc` | 0.00041 | 0.0309 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_plus` | 2.00 ✅ |
| `ma_geometry__dist` | 1.89 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.87 ✅ |
| `ma_geometry__dist_lag1` | 1.84 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.78 ✅ |
| `ma_cross_context__vol_rank_200` | 1.68 ✅ |
| `ma_cross_context__bb_width_20` | 1.58 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.46 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.36 ✅ |
| `ma_geometry__dist_acc` | 1.30 ✅ |
| `ma_cross_context__adx_slope_5` | 1.22 ✅ |
| `ma_geometry__n_cross_100` | 1.14 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.12 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05115, top_mi=0.0984, max_vif=2.00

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_xlong_slope_20](plots/joint_ma_geometry_ext_xlong_slope_20.png)
