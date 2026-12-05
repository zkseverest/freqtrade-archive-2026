# Feature Lab: fn_XRP_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'margin', 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.04686 | 0.0511 |
| 2 | `ma_cross_context__atr_change_10` | 0.01352 | 0.0108 |
| 3 | `ma_cross_context__bb_width_20` | 0.01025 | 0.0502 |
| 4 | `ma_cross_context__dist_low_w2` | 0.00999 | 0.0707 |
| 5 | `ma_geometry__dist_z_50` | 0.00788 | 0.0000 |
| 6 | `ma_geometry__approach_gap` | 0.00708 | 0.0255 |
| 7 | `ma_geometry_ext__xlong_slope_20` | 0.00454 | 0.0322 |
| 8 | `ma_cross_context__dist_high_w1` | 0.00407 | 0.0662 |
| 9 | `ma_cross_context__cusum_fill_pos_f` | 0.00383 | 0.0598 |
| 10 | `ma_geometry__dist_lag5` | 0.00378 | 0.0388 |
| 11 | `ma_geometry__slope_long_20` | 0.00355 | 0.0031 |
| 12 | `ma_cross_context__dist_low_m1` | 0.00344 | 0.0116 |
| 13 | `ma_geometry__bar_above_long` | 0.00289 | 0.0000 |
| 14 | `ma_geometry_ext__px_vs_mid` | 0.00258 | 0.0396 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 5.13 ⚠️ |
| `ma_cross_context__bb_width_20` | 4.61 ✅ |
| `ma_cross_context__parkinson_20` | 4.51 ✅ |
| `ma_geometry__dist_lag5` | 3.89 ✅ |
| `ma_geometry__slope_long_20` | 3.79 ✅ |
| `ma_geometry__dist_z_50` | 3.74 ✅ |
| `ma_geometry__bar_above_long` | 3.42 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 3.16 ✅ |
| `ma_cross_context__dist_high_w1` | 2.01 ✅ |
| `ma_cross_context__dist_low_w2` | 1.99 ✅ |
| `ma_cross_context__dist_low_m1` | 1.75 ✅ |
| `ma_cross_context__atr_change_10` | 1.32 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.13 ✅ |
| `ma_geometry__approach_gap` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04686, top_mi=0.0707, max_vif=5.13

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
