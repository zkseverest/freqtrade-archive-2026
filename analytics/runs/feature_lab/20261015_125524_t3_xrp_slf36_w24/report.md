# Feature Lab: t3_xrp_slf36_w24

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__bars_since_px_cross_short` | 0.01344 | 0.0000 |
| 2 | `ma_cross_context__gap_low_w1_m1` | 0.01158 | 0.0229 |
| 3 | `ma_cross_context__bb_width_20` | 0.01080 | 0.0075 |
| 4 | `ma_geometry__efficiency_20` | 0.00941 | 0.0000 |
| 5 | `ma_cross_context__parkinson_20` | 0.00888 | 0.0033 |
| 6 | `ma_geometry__dist_acc` | 0.00692 | 0.0038 |
| 7 | `ma_cross_context__bars_since_high_w1` | 0.00644 | 0.0145 |
| 8 | `ma_geometry__slope_long_r2_20` | 0.00560 | 0.0269 |
| 9 | `ma_cross_context__cusum_align_f_s` | 0.00506 | 0.0069 |
| 10 | `ma_geometry__lower_wick` | 0.00453 | 0.0000 |
| 11 | `ma_cross_context__cusum_fill_pos_f` | 0.00404 | 0.0118 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00366 | 0.0218 |
| 13 | `ma_geometry__dist_z_50` | 0.00360 | 0.0013 |
| 14 | `ma_geometry_ext__xlong_slope_20` | 0.00337 | 0.0131 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.77 ✅ |
| `ma_cross_context__parkinson_20` | 4.63 ✅ |
| `ma_geometry__dist_z_50` | 2.77 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.62 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.62 ✅ |
| `ma_geometry__dist_acc` | 1.59 ✅ |
| `ma_geometry__lower_wick` | 1.38 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.35 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.26 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.26 ✅ |
| `ma_geometry__efficiency_20` | 1.16 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.16 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.10 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01344, top_mi=0.0269, max_vif=4.77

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_geometry_ext_bars_since_px_cross_short](plots/joint_ma_geometry_ext_bars_since_px_cross_short.png)
