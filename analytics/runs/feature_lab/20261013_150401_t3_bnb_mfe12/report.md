# Feature Lab: t3_bnb_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `BNB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__upper_wick` | 0.01344 | 0.0000 |
| 2 | `ma_geometry__efficiency_20` | 0.01132 | 0.0000 |
| 3 | `ma_cross_context__adx_slope_5` | 0.00955 | 0.0134 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00648 | 0.0148 |
| 5 | `ma_cross_context__di_minus` | 0.00560 | 0.0092 |
| 6 | `ma_cross_context__bars_since_low_w1` | 0.00502 | 0.0220 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00488 | 0.0078 |
| 8 | `ma_cross_context__parkinson_20` | 0.00467 | 0.0530 |
| 9 | `ma_geometry_ext__slope_short_std_20` | 0.00400 | 0.0028 |
| 10 | `ma_geometry__approach_gap` | 0.00371 | 0.0000 |
| 11 | `ma_cross_context__cusum_bars_since_f` | 0.00345 | 0.0297 |
| 12 | `ma_geometry__prev_state_len` | 0.00338 | 0.0704 |
| 13 | `ma_cross_context__rvol_ratio_10_50` | 0.00324 | 0.0000 |
| 14 | `ma_geometry__dist_lag1` | 0.00287 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_minus` | 2.03 ✅ |
| `ma_geometry__dist_lag1` | 1.82 ✅ |
| `ma_geometry__prev_state_len` | 1.71 ✅ |
| `ma_cross_context__vol_x_adx` | 1.68 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.55 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.52 ✅ |
| `ma_cross_context__adx_slope_5` | 1.39 ✅ |
| `ma_geometry__approach_gap` | 1.37 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.35 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.32 ✅ |
| `ma_cross_context__parkinson_20` | 1.30 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.29 ✅ |
| `ma_geometry__efficiency_20` | 1.19 ✅ |
| `ma_geometry__upper_wick` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01344, top_mi=0.0704, max_vif=2.03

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
