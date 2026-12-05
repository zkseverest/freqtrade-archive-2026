# Feature Lab: t2_ltc_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.02917 | 0.0244 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.01339 | 0.0452 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01109 | 0.0253 |
| 4 | `ma_geometry__slope_long_5` | 0.01091 | 0.0366 |
| 5 | `ma_cross_context__dist_low_w1` | 0.00616 | 0.0121 |
| 6 | `ma_cross_context__cusum_fill_neg_f` | 0.00554 | 0.0076 |
| 7 | `ma_cross_context__bb_width_20` | 0.00527 | 0.0064 |
| 8 | `ma_geometry__dist_pct_rank_200` | 0.00496 | 0.0023 |
| 9 | `ma_geometry_ext__ma_long_env_pos` | 0.00394 | 0.0249 |
| 10 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00394 | 0.0241 |
| 11 | `ma_geometry__n_cross_50` | 0.00304 | 0.0113 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00258 | 0.0096 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00243 | 0.0000 |
| 14 | `ma_geometry__n_cross_100` | 0.00204 | 0.0120 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 3.25 ✅ |
| `ma_cross_context__vol_rank_200` | 2.35 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.28 ✅ |
| `ma_geometry__slope_long_5` | 2.19 ✅ |
| `ma_cross_context__dist_low_w1` | 2.06 ✅ |
| `ma_geometry__n_cross_50` | 2.01 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.91 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 1.90 ✅ |
| `ma_cross_context__bb_width_20` | 1.86 ✅ |
| `ma_geometry__n_cross_100` | 1.72 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.32 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.23 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.22 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02917, top_mi=0.0452, max_vif=3.25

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
