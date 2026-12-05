# Feature Lab: t2_egld_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `EGLD/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__slope_long_r2_20` | 0.01659 | 0.0000 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01600 | 0.0355 |
| 3 | `ma_cross_context__dist_high_w1` | 0.01574 | 0.0194 |
| 4 | `ma_cross_context__parkinson_20` | 0.01369 | 0.0200 |
| 5 | `ma_geometry__slope_long_3` | 0.01052 | 0.0000 |
| 6 | `ma_geometry__dist_std_20` | 0.00900 | 0.0000 |
| 7 | `ma_geometry__slope_short_streak` | 0.00771 | 0.0029 |
| 8 | `ma_cross_context__dist_low_w1` | 0.00721 | 0.0545 |
| 9 | `ma_cross_context__pos_in_m1` | 0.00635 | 0.0041 |
| 10 | `ma_geometry_ext__ma_long_env_pos` | 0.00626 | 0.0128 |
| 11 | `ma_geometry__lower_wick` | 0.00493 | 0.0252 |
| 12 | `ma_geometry__upper_wick` | 0.00318 | 0.0000 |
| 13 | `ma_geometry__slope_short_10` | 0.00313 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_short_10` | 4.05 ✅ |
| `ma_geometry__slope_short_streak` | 3.86 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 3.53 ✅ |
| `ma_cross_context__dist_high_w1` | 2.87 ✅ |
| `ma_geometry__slope_long_3` | 2.59 ✅ |
| `ma_cross_context__dist_low_w1` | 2.30 ✅ |
| `ma_geometry__dist_std_20` | 2.08 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.43 ✅ |
| `ma_cross_context__pos_in_m1` | 1.35 ✅ |
| `ma_cross_context__parkinson_20` | 1.13 ✅ |
| `ma_geometry__lower_wick` | 1.11 ✅ |
| `ma_geometry__upper_wick` | 1.09 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01659, top_mi=0.0545, max_vif=4.05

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
