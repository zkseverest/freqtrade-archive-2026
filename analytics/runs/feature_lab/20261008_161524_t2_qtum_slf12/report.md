# Feature Lab: t2_qtum_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 3.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.01656 | 0.0210 |
| 2 | `ma_cross_context__dist_low_w1` | 0.01491 | 0.0083 |
| 3 | `ma_geometry__dist_acc` | 0.01392 | 0.0000 |
| 4 | `ma_geometry__dist_lag1` | 0.00632 | 0.0000 |
| 5 | `ma_geometry__upper_wick` | 0.00587 | 0.0000 |
| 6 | `ma_geometry_ext__dist_reg_slope_10` | 0.00503 | 0.0005 |
| 7 | `ma_geometry_ext__slope_short_std_20` | 0.00288 | 0.0006 |
| 8 | `ma_cross_context__dist_high_m1` | 0.00267 | 0.0222 |
| 9 | `ma_geometry__dist_lag5` | 0.00237 | 0.0124 |
| 10 | `ma_cross_context__dist_low_w2` | 0.00210 | 0.0209 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00195 | 0.0119 |
| 12 | `ma_geometry_ext__dist_curv_10` | 0.00186 | 0.0191 |
| 13 | `ma_geometry__dist_std_20` | 0.00183 | 0.0016 |
| 14 | `ma_geometry__lower_wick` | 0.00131 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 8.87 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 4.37 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 4.03 ✅ |
| `ma_geometry__dist_lag1` | 3.55 ✅ |
| `ma_cross_context__dist_low_w1` | 2.71 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.62 ✅ |
| `ma_geometry__dist_std_20` | 2.41 ✅ |
| `ma_geometry__dist_acc` | 2.17 ✅ |
| `ma_cross_context__dist_low_w2` | 2.14 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.02 ✅ |
| `ma_cross_context__vol_x_adx` | 1.65 ✅ |
| `ma_cross_context__dist_high_m1` | 1.35 ✅ |
| `ma_geometry__lower_wick` | 1.05 ✅ |
| `ma_geometry__upper_wick` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01656, top_mi=0.0222, max_vif=8.87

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
