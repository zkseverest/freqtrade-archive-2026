# Feature Lab: pp_near_fa_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.01277 | 0.0002 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.01257 | 0.0168 |
| 3 | `ma_cross_context__dist_low_w2` | 0.01197 | 0.0021 |
| 4 | `ma_cross_context__dist_low_m1` | 0.00818 | 0.0312 |
| 5 | `ma_geometry__body_to_range` | 0.00765 | 0.0043 |
| 6 | `ma_geometry__upper_wick` | 0.00756 | 0.0379 |
| 7 | `ma_geometry_ext__dist_reg_slope_10` | 0.00728 | 0.0355 |
| 8 | `ma_geometry_ext__px_above_short_frac_20` | 0.00675 | 0.0105 |
| 9 | `ma_cross_context__bb_width_20` | 0.00636 | 0.0013 |
| 10 | `ma_geometry__slope_long_20` | 0.00570 | 0.0288 |
| 11 | `ma_geometry__approach_gap` | 0.00502 | 0.0640 |
| 12 | `ma_geometry__slope_long_10` | 0.00347 | 0.0135 |
| 13 | `ma_geometry_ext__px_above_long_frac_50` | 0.00347 | 0.0235 |
| 14 | `ma_cross_context__adx_rank_200` | 0.00292 | 0.0569 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 6.27 ⚠️ |
| `ma_geometry__slope_long_10` | 5.78 ⚠️ |
| `ma_geometry_ext__dist_reg_slope_10` | 5.51 ⚠️ |
| `ma_cross_context__dist_low_w2` | 2.58 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 2.36 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.36 ✅ |
| `ma_cross_context__bb_width_20` | 2.23 ✅ |
| `ma_cross_context__dist_low_m1` | 2.02 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.75 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.72 ✅ |
| `ma_cross_context__adx_rank_200` | 1.53 ✅ |
| `ma_geometry__body_to_range` | 1.26 ✅ |
| `ma_geometry__upper_wick` | 1.22 ✅ |
| `ma_geometry__approach_gap` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01277, top_mi=0.0640, max_vif=6.27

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
