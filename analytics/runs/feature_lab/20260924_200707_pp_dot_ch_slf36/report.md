# Feature Lab: pp_dot_ch_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_geometry__dist_acc` | 0.03016 | 0.0012 |
| 2 | `ma_cross_context__vol_rank_200` | 0.02036 | 0.0059 |
| 3 | `ma_geometry__bar_range` | 0.01832 | 0.0124 |
| 4 | `ma_cross_context__dist_low_m1` | 0.01225 | 0.0172 |
| 5 | `ma_cross_context__vol_x_adx` | 0.01153 | 0.0027 |
| 6 | `ma_geometry__dist_min_20` | 0.00825 | 0.0079 |
| 7 | `ma_geometry_ext__dist_reg_r2_10` | 0.00714 | 0.0197 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00674 | 0.0101 |
| 9 | `ma_geometry__efficiency_20` | 0.00666 | 0.0012 |
| 10 | `ma_geometry__upper_wick` | 0.00639 | 0.0000 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00422 | 0.0069 |
| 12 | `ma_geometry_ext__curv_short_5` | 0.00408 | 0.0031 |
| 13 | `ma_geometry__dist_max_20` | 0.00352 | 0.0000 |
| 14 | `ma_cross_context__pos_in_w2` | 0.00349 | 0.0145 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 8.48 ⚠️ |
| `ma_cross_context__dist_high_w2` | 4.71 ✅ |
| `ma_cross_context__dist_low_w2` | 4.47 ✅ |
| `ma_geometry__dist_min_20` | 2.45 ✅ |
| `ma_cross_context__vol_rank_200` | 2.26 ✅ |
| `ma_cross_context__vol_x_adx` | 2.18 ✅ |
| `ma_geometry__dist_max_20` | 2.12 ✅ |
| `ma_cross_context__dist_low_m1` | 2.06 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.50 ✅ |
| `ma_geometry__dist_acc` | 1.27 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.24 ✅ |
| `ma_geometry__efficiency_20` | 1.24 ✅ |
| `ma_geometry__bar_range` | 1.21 ✅ |
| `ma_geometry__upper_wick` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03016, top_mi=0.0197, max_vif=8.48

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
