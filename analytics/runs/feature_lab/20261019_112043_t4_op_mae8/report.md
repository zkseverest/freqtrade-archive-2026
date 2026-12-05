# Feature Lab: t4_op_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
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
| 1 | `ma_geometry_ext__curv_long_10` | 0.00995 | 0.0079 |
| 2 | `ma_geometry_ext__curv_short_5` | 0.00813 | 0.0136 |
| 3 | `ma_geometry_ext__dist_curv_10` | 0.00764 | 0.0000 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.00732 | 0.0680 |
| 5 | `ma_geometry_ext__px_vs_xlong` | 0.00662 | 0.0000 |
| 6 | `ma_geometry__dist_max_20` | 0.00495 | 0.0000 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.00448 | 0.0383 |
| 8 | `ma_geometry__dist_min_20` | 0.00357 | 0.0260 |
| 9 | `ma_geometry__efficiency_20` | 0.00345 | 0.0000 |
| 10 | `ma_cross_context__dist_low_m1` | 0.00332 | 0.0544 |
| 11 | `ma_cross_context__di_minus` | 0.00322 | 0.0000 |
| 12 | `ma_geometry__dist_pct` | 0.00310 | 0.0000 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00219 | 0.0000 |
| 14 | `ma_cross_context__expansion_age` | 0.00183 | 0.0031 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__curv_long_10` | 6.22 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 5.77 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 4.91 ✅ |
| `ma_geometry__dist_min_20` | 4.91 ✅ |
| `ma_geometry__dist_max_20` | 3.82 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.32 ✅ |
| `ma_geometry__dist_pct` | 3.02 ✅ |
| `ma_cross_context__di_minus` | 2.92 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.72 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.56 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.55 ✅ |
| `ma_geometry__efficiency_20` | 1.37 ✅ |
| `ma_cross_context__dist_low_m1` | 1.35 ✅ |
| `ma_cross_context__expansion_age` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00995, top_mi=0.0680, max_vif=6.22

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

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)

![joint_ma_geometry_ext_dist_curv_10](plots/joint_ma_geometry_ext_dist_curv_10.png)
