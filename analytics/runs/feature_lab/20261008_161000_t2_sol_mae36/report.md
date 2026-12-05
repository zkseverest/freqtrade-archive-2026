# Feature Lab: t2_sol_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__slope_long_r2_20` | 0.02027 | 0.0442 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01556 | 0.0093 |
| 3 | `ma_cross_context__parkinson_20` | 0.01478 | 0.0587 |
| 4 | `ma_geometry_ext__ribbon_width` | 0.01006 | 0.0174 |
| 5 | `ma_geometry__dist_min_20` | 0.00818 | 0.0073 |
| 6 | `ma_cross_context__di_minus` | 0.00771 | 0.0069 |
| 7 | `ma_geometry__body_to_range` | 0.00601 | 0.0000 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00470 | 0.0000 |
| 9 | `ma_geometry__n_cross_100` | 0.00439 | 0.0000 |
| 10 | `ma_cross_context__cusum_flips_96` | 0.00321 | 0.0552 |
| 11 | `ma_geometry_ext__curv_short_5` | 0.00278 | 0.0148 |
| 12 | `ma_cross_context__pos_in_w2` | 0.00242 | 0.0488 |
| 13 | `ma_geometry_ext__xlong_slope_20` | 0.00212 | 0.0596 |
| 14 | `ma_geometry__lower_wick` | 0.00211 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_minus` | 3.88 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.92 ✅ |
| `ma_geometry__dist_min_20` | 2.83 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.04 ✅ |
| `ma_cross_context__pos_in_w2` | 1.70 ✅ |
| `ma_geometry__lower_wick` | 1.65 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.56 ✅ |
| `ma_geometry__n_cross_100` | 1.41 ✅ |
| `ma_cross_context__vol_x_adx` | 1.36 ✅ |
| `ma_cross_context__parkinson_20` | 1.24 ✅ |
| `ma_geometry__body_to_range` | 1.24 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.19 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.19 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02027, top_mi=0.0596, max_vif=3.88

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
