# Feature Lab: t2_aave_mae18_w24

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.03223 | 0.1231 |
| 2 | `ma_cross_context__dist_high_w2` | 0.01722 | 0.0720 |
| 3 | `ma_geometry__lower_wick` | 0.01117 | 0.0098 |
| 4 | `ma_cross_context__adx_28` | 0.00913 | 0.0576 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00789 | 0.0147 |
| 6 | `ma_cross_context__dist_low_w1` | 0.00712 | 0.0129 |
| 7 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00694 | 0.0230 |
| 8 | `ma_cross_context__bb_width_20` | 0.00652 | 0.0715 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00581 | 0.0389 |
| 10 | `ma_cross_context__di_ratio` | 0.00537 | 0.0046 |
| 11 | `ma_geometry_ext__xlong_slope_20` | 0.00520 | 0.0353 |
| 12 | `ma_geometry_ext__ribbon_width` | 0.00511 | 0.0067 |
| 13 | `ma_geometry__dist_lag1` | 0.00506 | 0.0051 |
| 14 | `ma_geometry_ext__slope_rank_short_100` | 0.00342 | 0.0319 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 5.09 ⚠️ |
| `ma_geometry_ext__xlong_slope_20` | 4.06 ✅ |
| `ma_cross_context__dist_high_w2` | 3.99 ✅ |
| `ma_cross_context__di_ratio` | 3.12 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.99 ✅ |
| `ma_geometry__dist_lag1` | 2.95 ✅ |
| `ma_cross_context__adx_28` | 2.44 ✅ |
| `ma_cross_context__dist_low_w1` | 2.11 ✅ |
| `ma_cross_context__vol_rank_200` | 2.08 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.52 ✅ |
| `ma_cross_context__bb_width_20` | 1.49 ✅ |
| `ma_geometry__lower_wick` | 1.24 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.17 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03223, top_mi=0.1231, max_vif=5.09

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
