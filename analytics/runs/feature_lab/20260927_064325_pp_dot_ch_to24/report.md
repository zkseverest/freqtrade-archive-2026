# Feature Lab: pp_dot_ch_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.01834 | 0.0087 |
| 2 | `ma_cross_context__dist_low_w2` | 0.01238 | 0.0196 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.01174 | 0.0014 |
| 4 | `ma_cross_context__cusum_fill_neg_f` | 0.01123 | 0.0055 |
| 5 | `ma_geometry__bar_range` | 0.01067 | 0.0219 |
| 6 | `ma_geometry_ext__curv_long_10` | 0.01041 | 0.0284 |
| 7 | `ma_geometry_ext__dist_curv_10` | 0.00956 | 0.0106 |
| 8 | `ma_cross_context__atr_change_10` | 0.00951 | 0.0490 |
| 9 | `ma_geometry_ext__ribbon_order` | 0.00657 | 0.0087 |
| 10 | `ma_cross_context__adx_rank_200` | 0.00634 | 0.0061 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00582 | 0.0479 |
| 12 | `ma_cross_context__expansion_age` | 0.00533 | 0.0660 |
| 13 | `ma_geometry_ext__dist_reg_r2_10` | 0.00466 | 0.0083 |
| 14 | `ma_cross_context__gap_low_w1_m1` | 0.00450 | 0.0117 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w2` | 2.12 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.11 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.80 ✅ |
| `ma_cross_context__dist_low_w2` | 1.64 ✅ |
| `ma_geometry_ext__dist_curv_10` | 1.63 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.52 ✅ |
| `ma_cross_context__atr_change_10` | 1.38 ✅ |
| `ma_cross_context__expansion_age` | 1.34 ✅ |
| `ma_cross_context__parkinson_20` | 1.26 ✅ |
| `ma_cross_context__adx_rank_200` | 1.26 ✅ |
| `ma_geometry__bar_range` | 1.14 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.14 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.10 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01834, top_mi=0.0660, max_vif=2.12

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
