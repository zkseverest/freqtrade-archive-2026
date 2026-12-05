# Feature Lab: pp_dot_fa_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_rank_200` | 0.03908 | 0.0292 |
| 2 | `ma_cross_context__cusum_fill_neg_s` | 0.01185 | 0.0142 |
| 3 | `ma_cross_context__pos_in_w2` | 0.00879 | 0.0104 |
| 4 | `ma_cross_context__dist_low_w1` | 0.00729 | 0.0103 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00685 | 0.0061 |
| 6 | `ma_cross_context__gap_low_w1_m1` | 0.00617 | 0.0267 |
| 7 | `ma_cross_context__bb_width_20` | 0.00587 | 0.0070 |
| 8 | `ma_geometry_ext__dist_reg_r2_10` | 0.00514 | 0.0155 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00290 | 0.0221 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00283 | 0.0053 |
| 11 | `ma_geometry_ext__dist_reg_slope_10` | 0.00267 | 0.0108 |
| 12 | `ma_cross_context__cusum_flips_96` | 0.00263 | 0.0173 |
| 13 | `ma_cross_context__adx_14` | 0.00254 | 0.0000 |
| 14 | `ma_geometry__dist_z_50` | 0.00247 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 2.80 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.43 ✅ |
| `ma_geometry__dist_z_50` | 2.42 ✅ |
| `ma_cross_context__bb_width_20` | 2.07 ✅ |
| `ma_cross_context__dist_low_w1` | 1.92 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 1.73 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.51 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.45 ✅ |
| `ma_cross_context__adx_14` | 1.39 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.37 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.29 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.15 ✅ |
| `ma_cross_context__adx_slope_5` | 1.11 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03908, top_mi=0.0292, max_vif=2.80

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

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)
