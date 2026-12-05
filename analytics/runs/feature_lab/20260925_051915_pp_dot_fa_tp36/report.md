# Feature Lab: pp_dot_fa_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.01262 | 0.0150 |
| 2 | `ma_cross_context__adx_14` | 0.00924 | 0.0027 |
| 3 | `ma_geometry__dist_z_50` | 0.00898 | 0.0171 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00822 | 0.0257 |
| 5 | `ma_cross_context__di_plus` | 0.00650 | 0.0068 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00485 | 0.0043 |
| 7 | `ma_cross_context__parkinson_20` | 0.00476 | 0.0060 |
| 8 | `ma_cross_context__cusum_align_f_s` | 0.00407 | 0.0166 |
| 9 | `ma_geometry__dist_lag1` | 0.00397 | 0.0000 |
| 10 | `ma_geometry_ext__dist_reg_slope_10` | 0.00384 | 0.0133 |
| 11 | `ma_geometry_ext__mid_vs_long` | 0.00325 | 0.0136 |
| 12 | `ma_cross_context__cusum_net_s` | 0.00321 | 0.0066 |
| 13 | `ma_cross_context__pos_in_w2` | 0.00256 | 0.0064 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 4.29 ✅ |
| `ma_cross_context__dist_high_w2` | 3.53 ✅ |
| `ma_cross_context__bb_width_20` | 3.42 ✅ |
| `ma_cross_context__parkinson_20` | 3.23 ✅ |
| `ma_geometry__dist_lag1` | 2.86 ✅ |
| `ma_geometry__dist_z_50` | 2.56 ✅ |
| `ma_cross_context__di_plus` | 2.00 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.92 ✅ |
| `ma_cross_context__cusum_net_s` | 1.90 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.73 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.33 ✅ |
| `ma_cross_context__adx_14` | 1.27 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01262, top_mi=0.0257, max_vif=4.29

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
