# Feature Lab: pp_dot_ch_tp36_w24

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_std_20` | 0.03295 | 0.0111 |
| 2 | `ma_cross_context__adx_slope_5` | 0.02323 | 0.0299 |
| 3 | `ma_geometry__efficiency_20` | 0.01918 | 0.0252 |
| 4 | `ma_cross_context__dist_low_w2` | 0.01210 | 0.0278 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.01051 | 0.0131 |
| 6 | `ma_cross_context__parkinson_20` | 0.01030 | 0.0189 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00987 | 0.0000 |
| 8 | `ma_geometry_ext__dist_curv_10` | 0.00644 | 0.0171 |
| 9 | `ma_cross_context__cusum_fill_pos_s` | 0.00644 | 0.0359 |
| 10 | `ma_geometry_ext__bars_to_cross_est` | 0.00576 | 0.0000 |
| 11 | `ma_geometry__dist_min_20` | 0.00397 | 0.0000 |
| 12 | `ma_geometry__dist_acc` | 0.00359 | 0.0000 |
| 13 | `ma_geometry__dist` | 0.00326 | 0.0000 |
| 14 | `ma_geometry__slope_short_streak` | 0.00286 | 0.0474 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 4.74 ✅ |
| `ma_geometry__dist` | 3.63 ✅ |
| `ma_geometry__slope_short_streak` | 2.96 ✅ |
| `ma_geometry__dist_std_20` | 2.89 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.76 ✅ |
| `ma_cross_context__adx_slope_5` | 1.56 ✅ |
| `ma_cross_context__dist_low_w2` | 1.44 ✅ |
| `ma_geometry__dist_acc` | 1.38 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.37 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.31 ✅ |
| `ma_geometry__efficiency_20` | 1.26 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.16 ✅ |
| `ma_cross_context__parkinson_20` | 1.07 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03295, top_mi=0.0474, max_vif=4.74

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

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
