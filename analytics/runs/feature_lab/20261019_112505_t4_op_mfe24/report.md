# Feature Lab: t4_op_mfe24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__upper_wick` | 0.01465 | 0.0000 |
| 2 | `ma_geometry__bar_range` | 0.01394 | 0.0000 |
| 3 | `ma_cross_context__di_minus` | 0.01003 | 0.0294 |
| 4 | `ma_geometry_ext__short_vs_mid` | 0.00871 | 0.0000 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00783 | 0.0230 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00530 | 0.0000 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00499 | 0.0213 |
| 8 | `ma_cross_context__cusum_net_s` | 0.00442 | 0.0451 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00325 | 0.0016 |
| 10 | `ma_cross_context__parkinson_20` | 0.00299 | 0.0041 |
| 11 | `ma_geometry__dist_lag5` | 0.00282 | 0.0067 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00229 | 0.0622 |
| 13 | `ma_geometry__slope_short_r2_10` | 0.00199 | 0.0000 |
| 14 | `ma_cross_context__bars_since_high_w1` | 0.00176 | 0.0003 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__short_vs_mid` | 4.92 ✅ |
| `ma_geometry__dist_lag5` | 4.91 ✅ |
| `ma_cross_context__di_minus` | 2.33 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.07 ✅ |
| `ma_cross_context__cusum_net_s` | 1.88 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.58 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.47 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.45 ✅ |
| `ma_cross_context__parkinson_20` | 1.44 ✅ |
| `ma_geometry__bar_range` | 1.41 ✅ |
| `ma_geometry__upper_wick` | 1.39 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.22 ✅ |
| `ma_cross_context__adx_slope_5` | 1.17 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01465, top_mi=0.0622, max_vif=4.92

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

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
