# Feature Lab: pp_bch_ch_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__bb_width_rank_200` | 0.01928 | 0.1059 |
| 2 | `ma_geometry__dist_lag1` | 0.01319 | 0.0266 |
| 3 | `ma_cross_context__adx_slope_5` | 0.00878 | 0.0129 |
| 4 | `ma_cross_context__dist_high_m1` | 0.00739 | 0.0587 |
| 5 | `ma_cross_context__parkinson_20` | 0.00707 | 0.6653 |
| 6 | `ma_geometry__dist_pct` | 0.00649 | 0.0788 |
| 7 | `ma_geometry__dist_min_20` | 0.00616 | 0.0363 |
| 8 | `ma_geometry__slope_long_r2_20` | 0.00604 | 0.0248 |
| 9 | `ma_cross_context__atr_ratio_7_28` | 0.00603 | 0.0307 |
| 10 | `ma_geometry_ext__px_vs_xlong` | 0.00534 | 0.0112 |
| 11 | `ma_cross_context__range_w1` | 0.00523 | 0.0263 |
| 12 | `ma_geometry__slope_short_r2_10` | 0.00500 | 0.0188 |
| 13 | `ma_cross_context__cusum_fill_pos_s` | 0.00409 | 0.0161 |
| 14 | `ma_cross_context__range_m1_over_w1` | 0.00334 | 0.1046 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 3.43 ✅ |
| `ma_cross_context__range_m1_over_w1` | 3.40 ✅ |
| `ma_cross_context__range_w1` | 2.63 ✅ |
| `ma_geometry__dist_min_20` | 2.51 ✅ |
| `ma_cross_context__dist_high_m1` | 2.49 ✅ |
| `ma_geometry__dist_pct` | 2.03 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.87 ✅ |
| `ma_geometry__dist_lag1` | 1.84 ✅ |
| `ma_cross_context__parkinson_20` | 1.52 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.49 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.38 ✅ |
| `ma_cross_context__adx_slope_5` | 1.13 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.05 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01928, top_mi=0.6653, max_vif=3.43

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)
