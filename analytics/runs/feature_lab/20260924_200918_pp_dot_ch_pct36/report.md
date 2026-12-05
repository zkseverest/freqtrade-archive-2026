# Feature Lab: pp_dot_ch_pct36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_geometry_ext__dist_reg_r2_10` | 0.02553 | 0.0300 |
| 2 | `ma_geometry__dist_acc` | 0.01598 | 0.0070 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01116 | 0.0846 |
| 4 | `ma_cross_context__dist_low_w2` | 0.01086 | 0.0446 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00803 | 0.0071 |
| 6 | `ma_geometry_ext__dist_curv_10` | 0.00653 | 0.0326 |
| 7 | `ma_cross_context__di_minus` | 0.00642 | 0.0212 |
| 8 | `ma_geometry__body_to_range` | 0.00635 | 0.0354 |
| 9 | `ma_cross_context__dist_low_m1` | 0.00598 | 0.0163 |
| 10 | `ma_geometry__dist_min_20` | 0.00591 | 0.0000 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00590 | 0.0375 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00552 | 0.0475 |
| 13 | `ma_geometry_ext__ribbon_order` | 0.00410 | 0.0553 |
| 14 | `ma_cross_context__cusum_rate_96` | 0.00385 | 0.0618 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.64 ✅ |
| `ma_cross_context__di_minus` | 2.63 ✅ |
| `ma_cross_context__vol_x_adx` | 2.25 ✅ |
| `ma_cross_context__dist_low_w2` | 2.15 ✅ |
| `ma_cross_context__dist_low_m1` | 2.13 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.06 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.69 ✅ |
| `ma_geometry__dist_min_20` | 1.61 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.35 ✅ |
| `ma_geometry__dist_acc` | 1.34 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.32 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.11 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.11 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02553, top_mi=0.0846, max_vif=2.64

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

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)
