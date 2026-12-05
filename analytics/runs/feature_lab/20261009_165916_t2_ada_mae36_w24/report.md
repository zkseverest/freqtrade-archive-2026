# Feature Lab: t2_ada_mae36_w24

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_change_1` | 0.01316 | 0.0307 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.01197 | 0.0061 |
| 3 | `ma_cross_context__adx_28` | 0.01126 | 0.0085 |
| 4 | `ma_cross_context__pos_in_w2` | 0.01018 | 0.0497 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00890 | 0.0516 |
| 6 | `ma_geometry__dist_std_20` | 0.00781 | 0.0000 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00696 | 0.0322 |
| 8 | `ma_geometry__efficiency_20` | 0.00606 | 0.0122 |
| 9 | `ma_geometry_ext__dist_curv_10` | 0.00508 | 0.0000 |
| 10 | `ma_geometry__body_to_range` | 0.00446 | 0.0005 |
| 11 | `ma_cross_context__parkinson_20` | 0.00372 | 0.0000 |
| 12 | `ma_geometry__dist_pct` | 0.00348 | 0.0000 |
| 13 | `ma_geometry__dist_max_20` | 0.00289 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_w2` | 3.69 ✅ |
| `ma_geometry__dist_pct` | 3.09 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.67 ✅ |
| `ma_cross_context__dist_high_w2` | 2.63 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.85 ✅ |
| `ma_geometry__dist_std_20` | 1.79 ✅ |
| `ma_geometry__efficiency_20` | 1.64 ✅ |
| `ma_cross_context__adx_28` | 1.62 ✅ |
| `ma_geometry__dist_max_20` | 1.60 ✅ |
| `ma_cross_context__adx_change_1` | 1.55 ✅ |
| `ma_cross_context__parkinson_20` | 1.13 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |
| `ma_geometry__body_to_range` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01316, top_mi=0.0516, max_vif=3.69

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
