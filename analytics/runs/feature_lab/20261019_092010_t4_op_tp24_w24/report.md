# Feature Lab: t4_op_tp24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__upper_wick` | 0.05354 | 0.0000 |
| 2 | `ma_geometry_ext__slope_rank_short_100` | 0.03554 | 0.0631 |
| 3 | `ma_geometry_ext__mid_vs_long` | 0.01485 | 0.0063 |
| 4 | `ma_cross_context__dist_high_w2` | 0.01257 | 0.0000 |
| 5 | `ma_cross_context__adx_fast_slow` | 0.01149 | 0.0280 |
| 6 | `ma_geometry__dist_z_50` | 0.01064 | 0.0458 |
| 7 | `ma_geometry__efficiency_20` | 0.00963 | 0.0073 |
| 8 | `ma_geometry_ext__ribbon_width` | 0.00766 | 0.0000 |
| 9 | `ma_geometry__approach_gap` | 0.00730 | 0.0000 |
| 10 | `ma_cross_context__atr_change_10` | 0.00641 | 0.0092 |
| 11 | `ma_cross_context__dist_low_w1` | 0.00525 | 0.0310 |
| 12 | `ma_geometry__slope_short_r2_10` | 0.00483 | 0.0000 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00391 | 0.0202 |
| 14 | `ma_cross_context__adx_28` | 0.00323 | 0.0171 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 4.51 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 4.19 ✅ |
| `ma_cross_context__dist_low_w1` | 3.48 ✅ |
| `ma_geometry_ext__mid_vs_long` | 3.16 ✅ |
| `ma_cross_context__adx_28` | 3.14 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.82 ✅ |
| `ma_cross_context__adx_fast_slow` | 2.62 ✅ |
| `ma_cross_context__dist_high_w2` | 2.19 ✅ |
| `ma_cross_context__atr_change_10` | 1.49 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.47 ✅ |
| `ma_geometry__efficiency_20` | 1.30 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_geometry__upper_wick` | 1.21 ✅ |
| `ma_geometry__approach_gap` | 1.20 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05354, top_mi=0.0631, max_vif=4.51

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

![joint_ma_geometry_ext_mid_vs_long](plots/joint_ma_geometry_ext_mid_vs_long.png)

![joint_ma_geometry_ext_slope_rank_short_100](plots/joint_ma_geometry_ext_slope_rank_short_100.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
