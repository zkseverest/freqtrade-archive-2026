# Feature Lab: t3_1000shib_slf24_w24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__lower_wick` | 0.01612 | 0.0191 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01225 | 0.0001 |
| 3 | `ma_cross_context__dist_high_w1` | 0.01050 | 0.0137 |
| 4 | `ma_cross_context__gap_high_w1_m1` | 0.00808 | 0.0518 |
| 5 | `ma_geometry__upper_wick` | 0.00784 | 0.0314 |
| 6 | `ma_cross_context__cusum_net_s` | 0.00720 | 0.0059 |
| 7 | `ma_geometry_ext__ribbon_order` | 0.00608 | 0.0545 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00589 | 0.0416 |
| 9 | `ma_geometry__body_to_range` | 0.00576 | 0.0000 |
| 10 | `ma_geometry__bar_range` | 0.00455 | 0.0000 |
| 11 | `ma_geometry__slope_long_20` | 0.00437 | 0.0011 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00415 | 0.0000 |
| 13 | `ma_geometry__dist_max_20` | 0.00409 | 0.0118 |
| 14 | `ma_geometry__prev_state_len` | 0.00325 | 0.0078 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__bar_range` | 5.72 ⚠️ |
| `ma_geometry__slope_long_20` | 5.03 ⚠️ |
| `ma_geometry__lower_wick` | 4.94 ✅ |
| `ma_geometry__body_to_range` | 4.40 ✅ |
| `ma_geometry__upper_wick` | 3.72 ✅ |
| `ma_geometry__dist_max_20` | 3.55 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.05 ✅ |
| `ma_cross_context__dist_high_w1` | 1.61 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.55 ✅ |
| `ma_cross_context__cusum_net_s` | 1.40 ✅ |
| `ma_cross_context__vol_rank_200` | 1.39 ✅ |
| `ma_cross_context__adx_slope_5` | 1.34 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.34 ✅ |
| `ma_geometry__prev_state_len` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01612, top_mi=0.0545, max_vif=5.72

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
