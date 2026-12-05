# Feature Lab: t2_doge_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__lower_wick` | 0.00879 | 0.0000 |
| 2 | `ma_geometry__dist` | 0.00833 | 0.0000 |
| 3 | `ma_geometry_ext__slope_rank_short_100` | 0.00784 | 0.0217 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00766 | 0.0234 |
| 5 | `ma_geometry__body_to_range` | 0.00573 | 0.0000 |
| 6 | `ma_geometry_ext__px_vs_mid` | 0.00490 | 0.0000 |
| 7 | `ma_geometry_ext__xlong_slope_20` | 0.00413 | 0.0370 |
| 8 | `ma_cross_context__cusum_fill_neg_f` | 0.00390 | 0.0215 |
| 9 | `ma_cross_context__cusum_rate_96` | 0.00370 | 0.0014 |
| 10 | `ma_geometry_ext__curv_short_5` | 0.00363 | 0.0354 |
| 11 | `ma_geometry__dist_z_50` | 0.00253 | 0.0461 |
| 12 | `ma_cross_context__adx_14` | 0.00243 | 0.0231 |
| 13 | `ma_cross_context__dist_high_w1` | 0.00209 | 0.0146 |
| 14 | `ma_geometry__slope_long_r2_20` | 0.00162 | 0.0016 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 9.73 ⚠️ |
| `ma_geometry_ext__px_vs_mid` | 8.63 ⚠️ |
| `ma_geometry__dist` | 4.64 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.95 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 3.84 ✅ |
| `ma_geometry__dist_z_50` | 3.65 ✅ |
| `ma_cross_context__vol_rank_200` | 1.74 ✅ |
| `ma_cross_context__dist_high_w1` | 1.58 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.39 ✅ |
| `ma_cross_context__adx_14` | 1.34 ✅ |
| `ma_geometry__lower_wick` | 1.21 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.14 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.13 ✅ |
| `ma_geometry__body_to_range` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00879, top_mi=0.0461, max_vif=9.73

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

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)

![joint_ma_geometry_ext_slope_rank_short_100](plots/joint_ma_geometry_ext_slope_rank_short_100.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
