# Feature Lab: pp_hbar_fa_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01041 | 0.0088 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.00852 | 0.0013 |
| 3 | `ma_geometry__upper_wick` | 0.00714 | 0.0161 |
| 4 | `ma_geometry__slope_short_10` | 0.00642 | 0.0004 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00606 | 0.0344 |
| 6 | `ma_cross_context__cusum_fill_pos_s` | 0.00594 | 0.0150 |
| 7 | `ma_cross_context__adx_28` | 0.00572 | 0.0001 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00551 | 0.0097 |
| 9 | `ma_cross_context__parkinson_20` | 0.00535 | 0.0008 |
| 10 | `ma_cross_context__dist_low_w1` | 0.00338 | 0.0138 |
| 11 | `ma_geometry__dist_z_50` | 0.00303 | 0.0000 |
| 12 | `ma_geometry_ext__slope_short_std_20` | 0.00268 | 0.0017 |
| 13 | `ma_geometry__dist_lag3` | 0.00268 | 0.0011 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.23 ✅ |
| `ma_cross_context__parkinson_20` | 3.71 ✅ |
| `ma_geometry__dist_lag3` | 2.30 ✅ |
| `ma_geometry__dist_z_50` | 1.71 ✅ |
| `ma_cross_context__vol_rank_200` | 1.67 ✅ |
| `ma_cross_context__adx_28` | 1.62 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.51 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.50 ✅ |
| `ma_geometry__slope_short_10` | 1.42 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.36 ✅ |
| `ma_cross_context__dist_low_w1` | 1.26 ✅ |
| `ma_cross_context__adx_slope_5` | 1.25 ✅ |
| `ma_geometry__upper_wick` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01041, top_mi=0.0344, max_vif=4.23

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

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
