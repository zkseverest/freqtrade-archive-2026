# Feature Lab: t2_aave_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.01536 | 0.0018 |
| 2 | `ma_cross_context__dist_high_w1` | 0.01356 | 0.0019 |
| 3 | `ma_cross_context__cusum_net_f` | 0.01175 | 0.0300 |
| 4 | `ma_cross_context__bb_width_20` | 0.01150 | 0.0072 |
| 5 | `ma_cross_context__cusum_flips_96` | 0.01027 | 0.0424 |
| 6 | `ma_geometry__dist_std_20` | 0.00993 | 0.0051 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00683 | 0.0088 |
| 8 | `ma_geometry__close_pos_in_bar` | 0.00526 | 0.0000 |
| 9 | `ma_geometry_ext__mid_vs_long` | 0.00449 | 0.0000 |
| 10 | `ma_geometry_ext__dist_curv_10` | 0.00419 | 0.0056 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00333 | 0.0236 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00276 | 0.0000 |
| 13 | `ma_geometry_ext__slope_rank_short_100` | 0.00247 | 0.0063 |
| 14 | `ma_geometry__dist` | 0.00233 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 5.70 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 3.56 ✅ |
| `ma_geometry__dist` | 3.11 ✅ |
| `ma_cross_context__dist_high_w1` | 2.77 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.55 ✅ |
| `ma_geometry_ext__mid_vs_long` | 2.41 ✅ |
| `ma_cross_context__bb_width_20` | 2.18 ✅ |
| `ma_geometry__dist_std_20` | 1.96 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.66 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.47 ✅ |
| `ma_cross_context__cusum_net_f` | 1.33 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.14 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.10 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01536, top_mi=0.0424, max_vif=5.70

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

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
