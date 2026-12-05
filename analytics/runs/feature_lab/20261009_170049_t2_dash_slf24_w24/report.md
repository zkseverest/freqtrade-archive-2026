# Feature Lab: t2_dash_slf24_w24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_cross_context__dist_high_w1` | 0.03046 | 0.0182 |
| 2 | `ma_geometry__close_pos_in_bar` | 0.01996 | 0.0223 |
| 3 | `ma_cross_context__dist_low_m1` | 0.00893 | 0.0210 |
| 4 | `ma_geometry__bar_range` | 0.00826 | 0.0162 |
| 5 | `ma_cross_context__cusum_align_f_s` | 0.00818 | 0.0369 |
| 6 | `ma_geometry__efficiency_20` | 0.00747 | 0.0000 |
| 7 | `ma_cross_context__pos_in_m1` | 0.00602 | 0.0140 |
| 8 | `ma_geometry_ext__px_vs_xlong` | 0.00432 | 0.0000 |
| 9 | `ma_cross_context__adx_slope_5` | 0.00383 | 0.0072 |
| 10 | `ma_cross_context__adx_28` | 0.00376 | 0.0049 |
| 11 | `ma_geometry__dist_lag1` | 0.00354 | 0.0000 |
| 12 | `ma_cross_context__bars_since_low_w1` | 0.00343 | 0.0345 |
| 13 | `ma_geometry__dist_std_20` | 0.00289 | 0.0000 |
| 14 | `ma_geometry_ext__mid_vs_long` | 0.00183 | 0.0392 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 4.87 ✅ |
| `ma_geometry__dist_lag1` | 4.18 ✅ |
| `ma_geometry_ext__mid_vs_long` | 3.33 ✅ |
| `ma_cross_context__pos_in_m1` | 2.91 ✅ |
| `ma_cross_context__adx_slope_5` | 2.00 ✅ |
| `ma_cross_context__adx_28` | 1.84 ✅ |
| `ma_cross_context__dist_low_m1` | 1.81 ✅ |
| `ma_cross_context__dist_high_w1` | 1.76 ✅ |
| `ma_geometry__dist_std_20` | 1.65 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.54 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.51 ✅ |
| `ma_geometry__efficiency_20` | 1.28 ✅ |
| `ma_geometry__bar_range` | 1.16 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03046, top_mi=0.0392, max_vif=4.87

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
