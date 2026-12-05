# Feature Lab: t4_op_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_high_w2` | 0.03906 | 0.0462 |
| 2 | `ma_cross_context__adx_28` | 0.02667 | 0.0412 |
| 3 | `ma_cross_context__vol_rank_200` | 0.02096 | 0.0495 |
| 4 | `ma_geometry__n_cross_100` | 0.01789 | 0.0131 |
| 5 | `ma_geometry__slope_long_10` | 0.01452 | 0.0000 |
| 6 | `ma_geometry__lower_wick` | 0.01074 | 0.0153 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.00852 | 0.0477 |
| 8 | `ma_geometry__efficiency_20` | 0.00492 | 0.0000 |
| 9 | `ma_geometry__prev_cross_dir` | 0.00293 | 0.0374 |
| 10 | `ma_cross_context__dist_low_w2` | 0.00230 | 0.0295 |
| 11 | `ma_cross_context__bars_since_low_w1` | 0.00179 | 0.0246 |
| 12 | `ma_geometry_ext__px_vs_xlong` | 0.00155 | 0.0141 |
| 13 | `ma_geometry_ext__px_above_short_frac_20` | 0.00126 | 0.0113 |
| 14 | `ma_geometry__dist_lag1` | 0.00101 | 0.0232 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 3.72 ✅ |
| `ma_geometry__prev_cross_dir` | 3.35 ✅ |
| `ma_geometry__dist_lag1` | 3.12 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 2.19 ✅ |
| `ma_cross_context__dist_high_w2` | 2.05 ✅ |
| `ma_cross_context__dist_low_w2` | 2.01 ✅ |
| `ma_cross_context__vol_rank_200` | 2.01 ✅ |
| `ma_geometry__slope_long_10` | 1.79 ✅ |
| `ma_cross_context__adx_28` | 1.72 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.50 ✅ |
| `ma_geometry__n_cross_100` | 1.35 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.16 ✅ |
| `ma_geometry__lower_wick` | 1.10 ✅ |
| `ma_geometry__efficiency_20` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03906, top_mi=0.0495, max_vif=3.72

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
