# Feature Lab: pp_dot_ch_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02732 | 0.0636 |
| 2 | `ma_geometry__body` | 0.01785 | 0.0000 |
| 3 | `ma_cross_context__vol_x_adx` | 0.01248 | 0.0699 |
| 4 | `ma_geometry_ext__ribbon_width` | 0.00987 | 0.0136 |
| 5 | `ma_geometry_ext__px_vs_xlong` | 0.00927 | 0.0187 |
| 6 | `ma_geometry_ext__bars_to_cross_est` | 0.00859 | 0.0076 |
| 7 | `ma_geometry__dist_max_20` | 0.00782 | 0.0000 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00701 | 0.0016 |
| 9 | `ma_geometry_ext__ma_long_env_pos` | 0.00470 | 0.0074 |
| 10 | `ma_cross_context__dist_low_w2` | 0.00457 | 0.0482 |
| 11 | `ma_cross_context__adx_14` | 0.00434 | 0.0274 |
| 12 | `ma_geometry_ext__ribbon_order` | 0.00432 | 0.0326 |
| 13 | `ma_geometry__slope_long_r2_20` | 0.00386 | 0.0000 |
| 14 | `ma_cross_context__cusum_fill_neg_f` | 0.00355 | 0.0084 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 6.61 ⚠️ |
| `ma_cross_context__vol_x_adx` | 4.19 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 3.28 ✅ |
| `ma_cross_context__pos_in_m1` | 2.76 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.70 ✅ |
| `ma_cross_context__adx_14` | 2.58 ✅ |
| `ma_cross_context__vol_rank_200` | 2.29 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.25 ✅ |
| `ma_cross_context__dist_low_w2` | 2.02 ✅ |
| `ma_geometry__body` | 1.88 ✅ |
| `ma_geometry__dist_max_20` | 1.72 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.19 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.14 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02732, top_mi=0.0699, max_vif=6.61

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_body](plots/joint_ma_geometry_body.png)
