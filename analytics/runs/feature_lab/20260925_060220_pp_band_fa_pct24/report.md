# Feature Lab: pp_band_fa_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.02218 | 0.0729 |
| 2 | `ma_cross_context__bb_width_20` | 0.01784 | 0.3170 |
| 3 | `ma_geometry_ext__ma_long_env_pos` | 0.01001 | 0.0089 |
| 4 | `ma_cross_context__dist_low_w1` | 0.00888 | 0.0528 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00774 | 0.0556 |
| 6 | `ma_geometry_ext__atr_vs_dist` | 0.00652 | 0.0128 |
| 7 | `ma_cross_context__atr_change_10` | 0.00642 | 0.0318 |
| 8 | `ma_geometry__bar_range` | 0.00642 | 0.0250 |
| 9 | `ma_cross_context__rvol_ratio_10_50` | 0.00554 | 0.0354 |
| 10 | `ma_geometry__dist_max_20` | 0.00534 | 0.0615 |
| 11 | `ma_cross_context__dist_high_w1` | 0.00492 | 0.0335 |
| 12 | `ma_geometry__bar_above_long` | 0.00443 | 0.0352 |
| 13 | `ma_geometry_ext__xlong_slope_20` | 0.00311 | 0.0114 |
| 14 | `ma_geometry_ext__dist_reg_r2_10` | 0.00273 | 0.0253 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 2.69 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.67 ✅ |
| `ma_geometry__bar_above_long` | 2.48 ✅ |
| `ma_cross_context__dist_low_w1` | 2.33 ✅ |
| `ma_cross_context__dist_high_w1` | 2.31 ✅ |
| `ma_cross_context__bb_width_20` | 2.28 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.22 ✅ |
| `ma_geometry__dist_max_20` | 2.16 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.07 ✅ |
| `ma_cross_context__atr_change_10` | 1.89 ✅ |
| `ma_cross_context__vol_x_adx` | 1.65 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.14 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.12 ✅ |
| `ma_geometry__bar_range` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02218, top_mi=0.3170, max_vif=2.69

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_ext_ma_long_env_pos](plots/joint_ma_geometry_ext_ma_long_env_pos.png)
