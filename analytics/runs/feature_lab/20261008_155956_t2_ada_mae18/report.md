# Feature Lab: t2_ada_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__dist_low_w2` | 0.02145 | 0.0480 |
| 2 | `ma_cross_context__adx_change_1` | 0.01474 | 0.0294 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01345 | 0.0331 |
| 4 | `ma_cross_context__parkinson_20` | 0.01216 | 0.0045 |
| 5 | `ma_geometry_ext__px_above_short_frac_20` | 0.01094 | 0.0270 |
| 6 | `ma_geometry__dist_max_20` | 0.00842 | 0.0000 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00565 | 0.0000 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00540 | 0.0006 |
| 9 | `ma_cross_context__dist_high_w2` | 0.00478 | 0.0474 |
| 10 | `ma_geometry__approach_gap` | 0.00343 | 0.1167 |
| 11 | `ma_geometry__lower_wick` | 0.00341 | 0.0000 |
| 12 | `ma_cross_context__di_plus` | 0.00327 | 0.0037 |
| 13 | `ma_cross_context__di_minus` | 0.00258 | 0.0401 |
| 14 | `ma_geometry_ext__xlong_slope_20` | 0.00245 | 0.0051 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_plus` | 3.47 ✅ |
| `ma_geometry__dist_max_20` | 3.34 ✅ |
| `ma_cross_context__di_minus` | 3.08 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 3.04 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.96 ✅ |
| `ma_cross_context__vol_rank_200` | 2.67 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.83 ✅ |
| `ma_cross_context__dist_high_w2` | 1.64 ✅ |
| `ma_cross_context__parkinson_20` | 1.48 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.48 ✅ |
| `ma_geometry__lower_wick` | 1.36 ✅ |
| `ma_cross_context__adx_change_1` | 1.28 ✅ |
| `ma_geometry__approach_gap` | 1.25 ✅ |
| `ma_cross_context__dist_low_w2` | 1.24 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02145, top_mi=0.1167, max_vif=3.47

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
