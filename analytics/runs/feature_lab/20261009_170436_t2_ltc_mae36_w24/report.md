# Feature Lab: t2_ltc_mae36_w24

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.01859 | 0.0167 |
| 2 | `ma_cross_context__di_plus` | 0.00913 | 0.0362 |
| 3 | `ma_cross_context__vol_rank_200` | 0.00860 | 0.0225 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.00827 | 0.0040 |
| 5 | `ma_cross_context__cusum_bars_since_s` | 0.00751 | 0.0110 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00458 | 0.0087 |
| 7 | `ma_geometry__slope_long_3` | 0.00331 | 0.0000 |
| 8 | `ma_geometry_ext__ribbon_order` | 0.00235 | 0.0263 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00231 | 0.0363 |
| 10 | `ma_cross_context__bars_since_high_w1` | 0.00210 | 0.0120 |
| 11 | `ma_cross_context__bb_width_20` | 0.00165 | 0.0512 |
| 12 | `ma_geometry__slope_long_5` | 0.00096 | 0.0000 |
| 13 | `ma_geometry__dist_z_50` | 0.00083 | 0.0000 |
| 14 | `ma_geometry__slope_short_streak` | 0.00021 | 0.0539 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_5` | 9.18 ⚠️ |
| `ma_geometry__slope_long_3` | 9.13 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.79 ⚠️ |
| `ma_cross_context__bb_width_20` | 5.71 ⚠️ |
| `ma_geometry__dist_z_50` | 3.71 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.79 ✅ |
| `ma_cross_context__di_plus` | 2.60 ✅ |
| `ma_cross_context__vol_rank_200` | 1.92 ✅ |
| `ma_geometry__slope_short_streak` | 1.86 ✅ |
| `ma_cross_context__dist_low_m1` | 1.81 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.74 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.68 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.63 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.58 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01859, top_mi=0.0539, max_vif=9.18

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
