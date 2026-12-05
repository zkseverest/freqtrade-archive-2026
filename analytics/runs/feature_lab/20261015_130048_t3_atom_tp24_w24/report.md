# Feature Lab: t3_atom_tp24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__lower_wick` | 0.01783 | 0.0236 |
| 2 | `ma_cross_context__cusum_fill_pos_s` | 0.00966 | 0.0193 |
| 3 | `ma_geometry__px_vs_long_pct` | 0.00908 | 0.0286 |
| 4 | `ma_geometry__dist_z_50` | 0.00904 | 0.0000 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00821 | 0.0624 |
| 6 | `ma_geometry__approach_gap` | 0.00721 | 0.0011 |
| 7 | `ma_cross_context__adx_28` | 0.00673 | 0.0102 |
| 8 | `ma_geometry__body_to_range` | 0.00673 | 0.0000 |
| 9 | `ma_cross_context__parkinson_20` | 0.00602 | 0.0082 |
| 10 | `ma_cross_context__adx_change_1` | 0.00591 | 0.0042 |
| 11 | `ma_cross_context__range_w1` | 0.00472 | 0.0083 |
| 12 | `ma_cross_context__dist_high_w1` | 0.00435 | 0.0622 |
| 13 | `ma_cross_context__bb_width_20` | 0.00358 | 0.0109 |
| 14 | `ma_geometry__dist_min_20` | 0.00348 | 0.0413 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.11 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.70 ✅ |
| `ma_cross_context__adx_change_1` | 3.80 ✅ |
| `ma_cross_context__dist_high_w1` | 3.79 ✅ |
| `ma_cross_context__adx_slope_5` | 3.33 ✅ |
| `ma_geometry__dist_min_20` | 3.13 ✅ |
| `ma_geometry__px_vs_long_pct` | 2.83 ✅ |
| `ma_cross_context__range_w1` | 2.75 ✅ |
| `ma_geometry__dist_z_50` | 2.13 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.57 ✅ |
| `ma_cross_context__adx_28` | 1.56 ✅ |
| `ma_geometry__lower_wick` | 1.52 ✅ |
| `ma_geometry__body_to_range` | 1.20 ✅ |
| `ma_geometry__approach_gap` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01783, top_mi=0.0624, max_vif=5.11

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_px_vs_long_pct](plots/joint_ma_geometry_px_vs_long_pct.png)
