# Feature Lab: t4_op_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 40, 'kind': 'ema'}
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
| 1 | `ma_cross_context__di_minus` | 0.01286 | 0.0262 |
| 2 | `ma_cross_context__adx_fast_slow` | 0.01153 | 0.0042 |
| 3 | `ma_geometry__efficiency_20` | 0.01144 | 0.0000 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.00375 | 0.0000 |
| 5 | `ma_cross_context__rvol_ratio_10_50` | 0.00370 | 0.0352 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00360 | 0.0129 |
| 7 | `ma_cross_context__cusum_rate_96` | 0.00334 | 0.0030 |
| 8 | `ma_geometry__upper_wick` | 0.00324 | 0.0000 |
| 9 | `ma_geometry_ext__px_above_short_frac_20` | 0.00260 | 0.0222 |
| 10 | `ma_cross_context__cusum_bars_since_s` | 0.00256 | 0.0148 |
| 11 | `ma_geometry__dist_pct` | 0.00252 | 0.0047 |
| 12 | `ma_cross_context__pos_in_w1` | 0.00198 | 0.0248 |
| 13 | `ma_geometry__dist_pct_rank_200` | 0.00176 | 0.0000 |
| 14 | `ma_cross_context__adx_slope_5` | 0.00176 | 0.0088 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w1` | 3.02 ✅ |
| `ma_geometry__dist_pct` | 2.93 ✅ |
| `ma_cross_context__di_minus` | 2.78 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.82 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.55 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.55 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.52 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.39 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.34 ✅ |
| `ma_geometry__upper_wick` | 1.32 ✅ |
| `ma_cross_context__adx_slope_5` | 1.26 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.19 ✅ |
| `ma_geometry__efficiency_20` | 1.13 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01286, top_mi=0.0352, max_vif=3.02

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
