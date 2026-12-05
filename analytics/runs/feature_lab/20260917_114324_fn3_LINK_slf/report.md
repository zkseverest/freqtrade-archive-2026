# Feature Lab: fn3_LINK_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'short': 10, 'long': 40, 'kind': 'sma', 'tp_mult': 3.0}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.01195 | 0.0235 |
| 2 | `ma_geometry__upper_wick` | 0.01058 | 0.0237 |
| 3 | `ma_geometry__dist_pct_rank_200` | 0.01013 | 0.0172 |
| 4 | `ma_geometry_ext__curv_short_5` | 0.00849 | 0.0000 |
| 5 | `ma_cross_context__cusum_net_s` | 0.00787 | 0.0086 |
| 6 | `ma_geometry_ext__curv_long_10` | 0.00710 | 0.0000 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.00699 | 0.0182 |
| 8 | `ma_geometry__dist_min_20` | 0.00656 | 0.0000 |
| 9 | `ma_cross_context__pos_in_m1` | 0.00643 | 0.0075 |
| 10 | `ma_geometry__efficiency_20` | 0.00567 | 0.0000 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00428 | 0.0095 |
| 12 | `ma_geometry__body_to_range` | 0.00337 | 0.0000 |
| 13 | `ma_cross_context__adx_14` | 0.00324 | 0.0161 |
| 14 | `ma_geometry_ext__px_above_short_frac_20` | 0.00313 | 0.0152 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_fill_pos_s` | 3.84 ✅ |
| `ma_cross_context__cusum_net_s` | 3.67 ✅ |
| `ma_geometry__dist_min_20` | 2.65 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.84 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.64 ✅ |
| `ma_cross_context__adx_14` | 1.52 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.48 ✅ |
| `ma_cross_context__vol_rank_200` | 1.47 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.39 ✅ |
| `ma_cross_context__pos_in_m1` | 1.35 ✅ |
| `ma_geometry__body_to_range` | 1.24 ✅ |
| `ma_geometry__efficiency_20` | 1.23 ✅ |
| `ma_geometry__upper_wick` | 1.22 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01195, top_mi=0.0237, max_vif=3.84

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

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
