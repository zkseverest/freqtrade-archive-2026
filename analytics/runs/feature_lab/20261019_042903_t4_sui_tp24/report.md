# Feature Lab: t4_sui_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `SUI/USDT:USDT` | **TF:** `2h` | **Range:** `20240101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__ribbon_width` | 0.02409 | 0.0000 |
| 2 | `ma_geometry__bar_range` | 0.02313 | 0.0149 |
| 3 | `ma_cross_context__cusum_rate_96` | 0.01797 | 0.0293 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.01636 | 0.0000 |
| 5 | `ma_geometry_ext__dist_curv_10` | 0.01472 | 0.0334 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.01434 | 0.0088 |
| 7 | `ma_cross_context__cusum_net_f` | 0.01366 | 0.0415 |
| 8 | `ma_geometry_ext__px_vs_xlong` | 0.01349 | 0.0074 |
| 9 | `ma_geometry__dist_std_20` | 0.01297 | 0.0029 |
| 10 | `ma_cross_context__rvol_20` | 0.01202 | 0.0210 |
| 11 | `ma_cross_context__dist_high_w2` | 0.01036 | 0.0216 |
| 12 | `ma_geometry_ext__slope_short_std_20` | 0.00915 | 0.0000 |
| 13 | `ma_geometry__dist_z_50` | 0.00645 | 0.0148 |
| 14 | `ma_geometry__n_cross_100` | 0.00638 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 3.90 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.78 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.40 ✅ |
| `ma_cross_context__dist_high_w2` | 2.89 ✅ |
| `ma_geometry__dist_std_20` | 2.31 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.10 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.00 ✅ |
| `ma_cross_context__rvol_20` | 1.99 ✅ |
| `ma_geometry__dist_z_50` | 1.55 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.47 ✅ |
| `ma_cross_context__cusum_net_f` | 1.33 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.21 ✅ |
| `ma_geometry__n_cross_100` | 1.19 ✅ |
| `ma_geometry__bar_range` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02409, top_mi=0.0415, max_vif=3.90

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

![joint_ma_cross_context_cusum_rate_96](plots/joint_ma_cross_context_cusum_rate_96.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
