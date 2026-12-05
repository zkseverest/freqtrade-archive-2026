# Feature Lab: pp_dot_fa_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_geometry__dist_z_50` | 0.00787 | 0.0000 |
| 2 | `ma_cross_context__vol_rank_200` | 0.00550 | 0.0391 |
| 3 | `ma_geometry__body_to_range` | 0.00486 | 0.0000 |
| 4 | `ma_cross_context__adx_14` | 0.00470 | 0.0060 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00459 | 0.0000 |
| 6 | `ma_cross_context__dist_high_w2` | 0.00447 | 0.0244 |
| 7 | `ma_geometry__slope_short_10` | 0.00402 | 0.0000 |
| 8 | `ma_cross_context__dist_high_m1` | 0.00394 | 0.0304 |
| 9 | `ma_geometry__dist_std_20` | 0.00360 | 0.0012 |
| 10 | `ma_geometry__approach_gap` | 0.00284 | 0.0000 |
| 11 | `ma_geometry_ext__dist_curv_10` | 0.00173 | 0.0118 |
| 12 | `ma_geometry__dist_lag5` | 0.00147 | 0.0211 |
| 13 | `ma_cross_context__adx_fast_slow` | 0.00144 | 0.0158 |
| 14 | `ma_geometry_ext__curv_long_10` | 0.00136 | 0.0159 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w2` | 3.09 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.91 ✅ |
| `ma_geometry__dist_lag5` | 2.86 ✅ |
| `ma_geometry__dist_z_50` | 2.82 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.46 ✅ |
| `ma_cross_context__dist_high_m1` | 2.41 ✅ |
| `ma_cross_context__adx_14` | 1.61 ✅ |
| `ma_geometry__slope_short_10` | 1.51 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.51 ✅ |
| `ma_cross_context__vol_rank_200` | 1.50 ✅ |
| `ma_geometry__approach_gap` | 1.13 ✅ |
| `ma_geometry__body_to_range` | 1.10 ✅ |
| `ma_geometry__dist_std_20` | 1.10 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00787, top_mi=0.0391, max_vif=3.09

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

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)
