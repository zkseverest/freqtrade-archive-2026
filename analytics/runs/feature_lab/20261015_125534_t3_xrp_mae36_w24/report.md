# Feature Lab: t3_xrp_mae36_w24

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.05691 | 0.0782 |
| 2 | `ma_cross_context__range_w1` | 0.01178 | 0.0512 |
| 3 | `ma_geometry__efficiency_20` | 0.01105 | 0.0225 |
| 4 | `ma_geometry__dist_pct` | 0.01009 | 0.0612 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.00798 | 0.0496 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00543 | 0.0516 |
| 7 | `ma_geometry_ext__curv_long_10` | 0.00463 | 0.0199 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00416 | 0.0615 |
| 9 | `ma_cross_context__bb_width_20` | 0.00390 | 0.0212 |
| 10 | `ma_geometry_ext__ma_long_env_pos` | 0.00348 | 0.0132 |
| 11 | `ma_cross_context__dist_low_m1` | 0.00303 | 0.0210 |
| 12 | `ma_geometry_ext__xlong_slope_20` | 0.00291 | 0.0182 |
| 13 | `ma_geometry__dist_std_20` | 0.00261 | 0.0258 |
| 14 | `ma_geometry_ext__dist_curv_10` | 0.00255 | 0.0019 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.11 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.87 ✅ |
| `ma_cross_context__range_w1` | 4.37 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.59 ✅ |
| `ma_cross_context__dist_low_m1` | 2.49 ✅ |
| `ma_geometry__dist_std_20` | 2.47 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.39 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.39 ✅ |
| `ma_cross_context__dist_low_w2` | 2.34 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.30 ✅ |
| `ma_geometry__dist_pct` | 2.27 ✅ |
| `ma_cross_context__vol_rank_200` | 1.97 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.76 ✅ |
| `ma_geometry__efficiency_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.05691, top_mi=0.0782, max_vif=5.11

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

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
