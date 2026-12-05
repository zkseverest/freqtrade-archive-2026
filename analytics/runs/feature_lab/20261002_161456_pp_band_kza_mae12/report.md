# Feature Lab: pp_band_kza_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__slope_short_std_20` | 0.01266 | 0.0046 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00999 | 0.0129 |
| 3 | `ma_cross_context__pos_in_w2` | 0.00974 | 0.0377 |
| 4 | `ma_geometry__dist_z_50` | 0.00827 | 0.0064 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00822 | 0.0135 |
| 6 | `ma_geometry__slope_long_5` | 0.00719 | 0.0000 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00694 | 0.0010 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00688 | 0.0048 |
| 9 | `ma_cross_context__di_plus` | 0.00563 | 0.0000 |
| 10 | `ma_geometry__upper_wick` | 0.00531 | 0.0090 |
| 11 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00470 | 0.0000 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00418 | 0.0520 |
| 13 | `ma_geometry_ext__dist_reg_slope_10` | 0.00372 | 0.0127 |
| 14 | `ma_geometry__slope_short_r2_10` | 0.00318 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__gap_high_w1_m1` | 4.32 ✅ |
| `ma_cross_context__dist_high_w2` | 3.39 ✅ |
| `ma_cross_context__range_m1_over_w1` | 3.31 ✅ |
| `ma_cross_context__pos_in_w2` | 3.15 ✅ |
| `ma_geometry__dist_z_50` | 2.89 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.81 ✅ |
| `ma_cross_context__di_plus` | 1.55 ✅ |
| `ma_cross_context__adx_slope_5` | 1.48 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.41 ✅ |
| `ma_cross_context__vol_rank_200` | 1.29 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.29 ✅ |
| `ma_geometry__slope_long_5` | 1.22 ✅ |
| `ma_geometry__upper_wick` | 1.16 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01266, top_mi=0.0520, max_vif=4.32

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

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
