# Feature Lab: t2_aave_r72

**Target:** `ma_cross_outcome` {'horizon': 72, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_plus` | 0.01699 | 0.0004 |
| 2 | `ma_cross_context__vol_x_adx` | 0.00953 | 0.0497 |
| 3 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00759 | 0.0114 |
| 4 | `ma_cross_context__adx_change_1` | 0.00584 | 0.0203 |
| 5 | `ma_geometry__dist_std_20` | 0.00491 | 0.0181 |
| 6 | `ma_cross_context__gap_low_w1_m1` | 0.00467 | 0.0433 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00463 | 0.0000 |
| 8 | `ma_cross_context__range_m1_over_w1` | 0.00439 | 0.0266 |
| 9 | `ma_cross_context__cusum_bars_since_s` | 0.00437 | 0.0926 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00286 | 0.0452 |
| 11 | `ma_geometry_ext__atr_vs_dist` | 0.00270 | 0.0295 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00200 | 0.0634 |
| 13 | `ma_cross_context__dist_high_w2` | 0.00125 | 0.0043 |
| 14 | `ma_cross_context__pos_in_w1` | 0.00108 | 0.0220 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__gap_high_w1_m1` | 5.47 ⚠️ |
| `ma_cross_context__range_m1_over_w1` | 5.16 ⚠️ |
| `ma_cross_context__gap_low_w1_m1` | 3.09 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.61 ✅ |
| `ma_cross_context__di_plus` | 2.08 ✅ |
| `ma_cross_context__pos_in_w1` | 2.06 ✅ |
| `ma_cross_context__dist_high_w2` | 2.06 ✅ |
| `ma_cross_context__vol_x_adx` | 2.02 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.83 ✅ |
| `ma_geometry__dist_std_20` | 1.67 ✅ |
| `ma_cross_context__adx_change_1` | 1.34 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.24 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.22 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01699, top_mi=0.0926, max_vif=5.47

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_ext_bars_since_px_cross_short](plots/joint_ma_geometry_ext_bars_since_px_cross_short.png)
