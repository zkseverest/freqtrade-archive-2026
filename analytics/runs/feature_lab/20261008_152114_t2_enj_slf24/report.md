# Feature Lab: t2_enj_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__lower_wick` | 0.01675 | 0.0123 |
| 2 | `ma_geometry__slope_long_20` | 0.01526 | 0.0065 |
| 3 | `ma_geometry__slope_long_3` | 0.01391 | 0.0486 |
| 4 | `ma_geometry__slope_short_streak` | 0.00777 | 0.0117 |
| 5 | `ma_cross_context__cusum_flips_96` | 0.00731 | 0.0594 |
| 6 | `ma_geometry__dist_acc` | 0.00634 | 0.0000 |
| 7 | `ma_geometry_ext__ribbon_order` | 0.00613 | 0.0449 |
| 8 | `ma_cross_context__parkinson_20` | 0.00583 | 0.0028 |
| 9 | `ma_geometry_ext__dist_reg_r2_10` | 0.00509 | 0.0118 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00508 | 0.0510 |
| 11 | `ma_cross_context__bars_since_low_w1` | 0.00487 | 0.0445 |
| 12 | `ma_geometry_ext__ribbon_width` | 0.00464 | 0.0287 |
| 13 | `ma_geometry__dist_z_50` | 0.00348 | 0.0000 |
| 14 | `ma_geometry__slope_short_r2_10` | 0.00347 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 7.74 ⚠️ |
| `ma_geometry__dist_z_50` | 6.24 ⚠️ |
| `ma_geometry__slope_long_3` | 2.76 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.26 ✅ |
| `ma_geometry__slope_short_streak` | 2.08 ✅ |
| `ma_geometry__slope_short_r2_10` | 2.07 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 2.04 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.49 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.44 ✅ |
| `ma_cross_context__parkinson_20` | 1.36 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.30 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.09 ✅ |
| `ma_geometry__dist_acc` | 1.07 ✅ |
| `ma_geometry__lower_wick` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01675, top_mi=0.0594, max_vif=7.74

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

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_slope_long_20](plots/joint_ma_geometry_slope_long_20.png)

![joint_ma_geometry_slope_long_3](plots/joint_ma_geometry_slope_long_3.png)
