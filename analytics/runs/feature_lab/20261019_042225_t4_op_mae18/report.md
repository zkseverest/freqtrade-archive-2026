# Feature Lab: t4_op_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__slope_long_r2_20` | 0.02349 | 0.0028 |
| 2 | `ma_cross_context__dist_high_w2` | 0.01901 | 0.0136 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.01336 | 0.0442 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.00705 | 0.0537 |
| 5 | `ma_geometry_ext__curv_long_10` | 0.00610 | 0.0070 |
| 6 | `ma_cross_context__range_w1` | 0.00509 | 0.0002 |
| 7 | `ma_geometry__n_cross_100` | 0.00504 | 0.0296 |
| 8 | `ma_cross_context__atr_change_10` | 0.00448 | 0.0342 |
| 9 | `ma_geometry_ext__bars_to_cross_est` | 0.00250 | 0.0068 |
| 10 | `ma_cross_context__cusum_fill_pos_s` | 0.00171 | 0.0188 |
| 11 | `ma_geometry__dist_min_20` | 0.00150 | 0.0321 |
| 12 | `ma_geometry__slope_short_r2_10` | 0.00125 | 0.0165 |
| 13 | `ma_geometry__dist_lag5` | 0.00119 | 0.0408 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 5.42 ⚠️ |
| `ma_geometry_ext__curv_long_10` | 4.43 ✅ |
| `ma_geometry__dist_lag5` | 2.73 ✅ |
| `ma_cross_context__range_w1` | 1.94 ✅ |
| `ma_cross_context__dist_high_w2` | 1.61 ✅ |
| `ma_cross_context__atr_change_10` | 1.60 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.44 ✅ |
| `ma_geometry__n_cross_100` | 1.43 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.33 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.27 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.24 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.23 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.02349, top_mi=0.0537, max_vif=5.42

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
