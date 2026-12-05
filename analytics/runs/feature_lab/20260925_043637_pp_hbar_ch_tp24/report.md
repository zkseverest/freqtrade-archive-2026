# Feature Lab: pp_hbar_ch_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__lower_wick` | 0.01273 | 0.0000 |
| 2 | `ma_geometry__slope_long_20` | 0.01074 | 0.0000 |
| 3 | `ma_geometry__efficiency_20` | 0.00757 | 0.0340 |
| 4 | `ma_cross_context__cusum_rate_96` | 0.00660 | 0.0593 |
| 5 | `ma_geometry__close_pos_in_bar` | 0.00600 | 0.0000 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00574 | 0.0036 |
| 7 | `ma_cross_context__adx_change_1` | 0.00547 | 0.0557 |
| 8 | `ma_geometry__dist_min_20` | 0.00396 | 0.0021 |
| 9 | `ma_cross_context__parkinson_20` | 0.00334 | 0.0159 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00278 | 0.0149 |
| 11 | `ma_cross_context__dist_low_m1` | 0.00272 | 0.0164 |
| 12 | `ma_geometry__dist_lag1` | 0.00156 | 0.0000 |
| 13 | `ma_cross_context__bb_width_20` | 0.00155 | 0.0207 |
| 14 | `ma_cross_context__break_w1` | 0.00138 | 0.0533 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.30 ⚠️ |
| `ma_cross_context__parkinson_20` | 3.49 ✅ |
| `ma_geometry__dist_lag1` | 2.84 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.83 ✅ |
| `ma_geometry__dist_min_20` | 2.17 ✅ |
| `ma_geometry__efficiency_20` | 1.99 ✅ |
| `ma_cross_context__break_w1` | 1.59 ✅ |
| `ma_geometry__slope_long_20` | 1.56 ✅ |
| `ma_cross_context__dist_low_m1` | 1.44 ✅ |
| `ma_cross_context__adx_change_1` | 1.42 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.41 ✅ |
| `ma_geometry__lower_wick` | 1.28 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.23 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01273, top_mi=0.0593, max_vif=5.30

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

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_slope_long_20](plots/joint_ma_geometry_slope_long_20.png)
