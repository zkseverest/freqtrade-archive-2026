# Feature Lab: pp_dot_fa_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__di_plus` | 0.00988 | 0.0023 |
| 2 | `ma_cross_context__di_ratio` | 0.00748 | 0.0067 |
| 3 | `ma_geometry__bar_range` | 0.00674 | 0.0154 |
| 4 | `ma_cross_context__pos_in_w1` | 0.00615 | 0.0034 |
| 5 | `ma_cross_context__adx_14` | 0.00614 | 0.0013 |
| 6 | `ma_cross_context__cusum_fill_neg_s` | 0.00585 | 0.0145 |
| 7 | `ma_cross_context__dist_high_w2` | 0.00566 | 0.0108 |
| 8 | `ma_geometry__dist_lag3` | 0.00553 | 0.0096 |
| 9 | `ma_geometry__dist_z_50` | 0.00532 | 0.0107 |
| 10 | `ma_geometry_ext__slope_short_std_20` | 0.00518 | 0.0118 |
| 11 | `ma_geometry__lower_wick` | 0.00490 | 0.0000 |
| 12 | `ma_geometry_ext__dist_reg_slope_10` | 0.00473 | 0.0087 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00327 | 0.0158 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 7.03 ⚠️ |
| `ma_cross_context__di_plus` | 5.61 ⚠️ |
| `ma_cross_context__pos_in_w1` | 2.80 ✅ |
| `ma_geometry__dist_z_50` | 2.55 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.22 ✅ |
| `ma_cross_context__dist_high_w2` | 2.12 ✅ |
| `ma_geometry__dist_lag3` | 1.94 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.79 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.71 ✅ |
| `ma_geometry__lower_wick` | 1.65 ✅ |
| `ma_geometry__bar_range` | 1.50 ✅ |
| `ma_cross_context__adx_14` | 1.23 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.00988, top_mi=0.0158, max_vif=7.03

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

![joint_ma_cross_context_di_ratio](plots/joint_ma_cross_context_di_ratio.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
