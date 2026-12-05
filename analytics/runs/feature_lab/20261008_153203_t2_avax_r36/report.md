# Feature Lab: t2_avax_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.02730 | 0.0297 |
| 2 | `ma_geometry__dist_pct_rank_200` | 0.01037 | 0.0000 |
| 3 | `ma_geometry_ext__xlong_slope_20` | 0.00569 | 0.0139 |
| 4 | `ma_geometry_ext__bars_to_cross_est` | 0.00518 | 0.0233 |
| 5 | `ma_cross_context__dist_low_w1` | 0.00517 | 0.0610 |
| 6 | `ma_geometry__efficiency_20` | 0.00485 | 0.0247 |
| 7 | `ma_cross_context__bb_width_20` | 0.00468 | 0.2065 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00439 | 0.0054 |
| 9 | `ma_cross_context__cusum_net_f` | 0.00410 | 0.0066 |
| 10 | `ma_geometry_ext__dist_curv_10` | 0.00394 | 0.0077 |
| 11 | `ma_cross_context__cusum_align_f_s` | 0.00354 | 0.0217 |
| 12 | `ma_cross_context__vol_rank_200` | 0.00343 | 0.1160 |
| 13 | `ma_geometry__dist_lag1` | 0.00201 | 0.0227 |
| 14 | `ma_cross_context__di_agree_dir` | 0.00192 | 0.0116 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_fill_neg_f` | 4.81 ✅ |
| `ma_cross_context__cusum_net_f` | 4.34 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.07 ✅ |
| `ma_geometry__dist_lag1` | 2.89 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.86 ✅ |
| `ma_cross_context__dist_low_w1` | 2.41 ✅ |
| `ma_cross_context__vol_rank_200` | 2.35 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.94 ✅ |
| `ma_cross_context__bb_width_20` | 1.92 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.80 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.60 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.55 ✅ |
| `ma_geometry__efficiency_20` | 1.15 ✅ |
| `ma_cross_context__di_agree_dir` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02730, top_mi=0.2065, max_vif=4.81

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_ext_xlong_slope_20](plots/joint_ma_geometry_ext_xlong_slope_20.png)
