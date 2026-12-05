# Feature Lab: pp_near_fa_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_w1` | 0.01031 | 0.0137 |
| 2 | `ma_geometry__lower_wick` | 0.00774 | 0.0000 |
| 3 | `ma_cross_context__atr_change_10` | 0.00534 | 0.0190 |
| 4 | `ma_cross_context__parkinson_20` | 0.00531 | 0.0123 |
| 5 | `ma_geometry__dist_max_20` | 0.00424 | 0.0257 |
| 6 | `ma_cross_context__gap_low_w1_m1` | 0.00399 | 0.0066 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00385 | 0.0260 |
| 8 | `ma_cross_context__bb_pos_20` | 0.00381 | 0.0213 |
| 9 | `ma_cross_context__pos_in_w1` | 0.00322 | 0.0012 |
| 10 | `ma_geometry__bar_range` | 0.00286 | 0.0229 |
| 11 | `ma_geometry__dist_z_50` | 0.00284 | 0.0057 |
| 12 | `ma_geometry__body_to_range` | 0.00283 | 0.0018 |
| 13 | `ma_geometry__dist_lag1` | 0.00209 | 0.0064 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 4.94 ✅ |
| `ma_cross_context__dist_high_w1` | 3.75 ✅ |
| `ma_cross_context__bb_pos_20` | 2.93 ✅ |
| `ma_geometry__dist_z_50` | 2.18 ✅ |
| `ma_geometry__dist_max_20` | 2.18 ✅ |
| `ma_geometry__lower_wick` | 1.95 ✅ |
| `ma_geometry__bar_range` | 1.92 ✅ |
| `ma_geometry__dist_lag1` | 1.82 ✅ |
| `ma_geometry__body_to_range` | 1.75 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.44 ✅ |
| `ma_cross_context__atr_change_10` | 1.36 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.26 ✅ |
| `ma_cross_context__parkinson_20` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01031, top_mi=0.0260, max_vif=4.94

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
