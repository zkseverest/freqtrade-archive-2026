# Feature Lab: pp_near_fa_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.01494 | 0.0399 |
| 2 | `ma_cross_context__gap_low_w1_m1` | 0.01260 | 0.0258 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.00766 | 0.0180 |
| 4 | `ma_cross_context__dist_low_m1` | 0.00732 | 0.0052 |
| 5 | `ma_geometry__approach_gap` | 0.00533 | 0.0000 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00499 | 0.0324 |
| 7 | `ma_geometry__dist_lag1` | 0.00491 | 0.0000 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00489 | 0.0082 |
| 9 | `ma_geometry__efficiency_20` | 0.00449 | 0.0083 |
| 10 | `ma_geometry__dist_min_20` | 0.00333 | 0.0144 |
| 11 | `ma_geometry__dist_z_50` | 0.00277 | 0.0080 |
| 12 | `ma_geometry__dist_lag3` | 0.00248 | 0.0000 |
| 13 | `ma_geometry__bar_range` | 0.00221 | 0.0382 |
| 14 | `ma_cross_context__cusum_bars_since_s` | 0.00201 | 0.0058 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_m1` | 6.24 ⚠️ |
| `ma_cross_context__gap_low_w1_m1` | 5.50 ⚠️ |
| `ma_geometry__dist_lag3` | 2.97 ✅ |
| `ma_geometry__dist_lag1` | 2.69 ✅ |
| `ma_geometry__dist_z_50` | 1.81 ✅ |
| `ma_geometry__dist_min_20` | 1.74 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.64 ✅ |
| `ma_cross_context__vol_x_adx` | 1.52 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.37 ✅ |
| `ma_cross_context__parkinson_20` | 1.27 ✅ |
| `ma_geometry__bar_range` | 1.26 ✅ |
| `ma_geometry__approach_gap` | 1.20 ✅ |
| `ma_geometry__efficiency_20` | 1.16 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01494, top_mi=0.0399, max_vif=6.24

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
