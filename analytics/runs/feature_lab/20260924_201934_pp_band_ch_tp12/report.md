# Feature Lab: pp_band_ch_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **12**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__slope_short_10` | 0.04782 | 0.0122 |
| 2 | `ma_geometry__dist_acc` | 0.00923 | 0.0011 |
| 3 | `ma_geometry__dist_max_20` | 0.00678 | 0.0052 |
| 4 | `ma_geometry__dist_lag1` | 0.00607 | 0.0036 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00565 | 0.0050 |
| 6 | `ma_geometry__body_to_range` | 0.00494 | 0.0063 |
| 7 | `ma_geometry_ext__px_vs_xlong` | 0.00486 | 0.0107 |
| 8 | `ma_cross_context__di_plus` | 0.00466 | 0.0005 |
| 9 | `ma_geometry_ext__slope_short_std_20` | 0.00400 | 0.0044 |
| 10 | `ma_geometry__dist_min_20` | 0.00368 | 0.0039 |
| 11 | `ma_geometry__prev_state_len` | 0.00360 | 0.0062 |
| 12 | `ma_geometry_ext__dist_reg_r2_10` | 0.00330 | 0.0070 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 5.37 ⚠️ |
| `ma_geometry__dist_min_20` | 4.09 ✅ |
| `ma_geometry__dist_max_20` | 3.13 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.62 ✅ |
| `ma_cross_context__di_plus` | 2.06 ✅ |
| `ma_geometry__dist_lag1` | 1.93 ✅ |
| `ma_geometry__dist_acc` | 1.68 ✅ |
| `ma_geometry__slope_short_10` | 1.31 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.19 ✅ |
| `ma_geometry__prev_state_len` | 1.15 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.14 ✅ |
| `ma_geometry__body_to_range` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=12, top_perm=0.04782, top_mi=0.0122, max_vif=5.37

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

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
