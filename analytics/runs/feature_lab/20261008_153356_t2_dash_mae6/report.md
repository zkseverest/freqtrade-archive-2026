# Feature Lab: t2_dash_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__curv_long_10` | 0.02987 | 0.0004 |
| 2 | `ma_geometry__efficiency_20` | 0.01961 | 0.0565 |
| 3 | `ma_cross_context__dist_high_w2` | 0.01537 | 0.0259 |
| 4 | `ma_cross_context__adx_rank_200` | 0.01353 | 0.0791 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.01191 | 0.0000 |
| 6 | `ma_geometry__dist_max_20` | 0.00653 | 0.0000 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00644 | 0.0000 |
| 8 | `ma_geometry__body_to_range` | 0.00522 | 0.0317 |
| 9 | `ma_cross_context__vol_x_adx` | 0.00508 | 0.0146 |
| 10 | `ma_geometry__dist_z_50` | 0.00457 | 0.0000 |
| 11 | `ma_cross_context__dist_high_w1` | 0.00447 | 0.0575 |
| 12 | `ma_cross_context__parkinson_20` | 0.00421 | 0.0267 |
| 13 | `ma_cross_context__vol_rank_200` | 0.00324 | 0.0675 |
| 14 | `ma_geometry__slope_long_r2_20` | 0.00311 | 0.0865 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_x_adx` | 6.74 ⚠️ |
| `ma_geometry__dist_max_20` | 4.68 ✅ |
| `ma_cross_context__vol_rank_200` | 4.40 ✅ |
| `ma_geometry_ext__curv_long_10` | 4.20 ✅ |
| `ma_cross_context__adx_rank_200` | 4.09 ✅ |
| `ma_geometry__dist_z_50` | 2.90 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.83 ✅ |
| `ma_cross_context__dist_high_w2` | 2.70 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.92 ✅ |
| `ma_cross_context__dist_high_w1` | 1.79 ✅ |
| `ma_cross_context__parkinson_20` | 1.34 ✅ |
| `ma_geometry__efficiency_20` | 1.18 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.10 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02987, top_mi=0.0865, max_vif=6.74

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

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)
