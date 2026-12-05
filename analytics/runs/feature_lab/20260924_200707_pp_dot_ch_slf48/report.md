# Feature Lab: pp_dot_ch_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__dist_acc` | 0.02498 | 0.0000 |
| 2 | `ma_geometry__bar_range` | 0.01964 | 0.0100 |
| 3 | `ma_geometry__dist_min_20` | 0.01327 | 0.0377 |
| 4 | `ma_cross_context__dist_low_w2` | 0.00785 | 0.0130 |
| 5 | `ma_cross_context__dist_low_m1` | 0.00660 | 0.0281 |
| 6 | `ma_geometry__slope_long_20` | 0.00558 | 0.0003 |
| 7 | `ma_geometry__dist_z_50` | 0.00533 | 0.0000 |
| 8 | `ma_cross_context__atr_change_10` | 0.00499 | 0.0028 |
| 9 | `ma_geometry__close_pos_in_bar` | 0.00326 | 0.0000 |
| 10 | `ma_cross_context__di_plus` | 0.00314 | 0.0010 |
| 11 | `ma_geometry_ext__px_vs_xlong` | 0.00300 | 0.0456 |
| 12 | `ma_cross_context__rvol_ratio_10_50` | 0.00236 | 0.0241 |
| 13 | `ma_cross_context__atr_ratio_7_28` | 0.00215 | 0.0072 |
| 14 | `ma_cross_context__cusum_dir_agree` | 0.00145 | 0.0637 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 9.22 ⚠️ |
| `ma_geometry__dist_z_50` | 4.74 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 4.64 ✅ |
| `ma_geometry__dist_min_20` | 4.15 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.21 ✅ |
| `ma_cross_context__di_plus` | 3.16 ✅ |
| `ma_cross_context__atr_change_10` | 3.00 ✅ |
| `ma_cross_context__dist_low_w2` | 2.41 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.38 ✅ |
| `ma_cross_context__dist_low_m1` | 2.22 ✅ |
| `ma_geometry__dist_acc` | 1.66 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.51 ✅ |
| `ma_geometry__bar_range` | 1.27 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02498, top_mi=0.0637, max_vif=9.22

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)

![joint_ma_geometry_dist_min_20](plots/joint_ma_geometry_dist_min_20.png)
