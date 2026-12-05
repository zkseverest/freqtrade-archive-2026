# Feature Lab: t2_qtum_slf18

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 3.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **99**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.00721 | 0.0281 |
| 2 | `ma_geometry__dist_acc` | 0.00625 | 0.0000 |
| 3 | `ma_cross_context__range_m1_over_w1` | 0.00609 | 0.0023 |
| 4 | `ma_geometry__upper_wick` | 0.00466 | 0.0000 |
| 5 | `ma_geometry_ext__bars_to_cross_est` | 0.00285 | 0.0238 |
| 6 | `ma_geometry__dist_std_20` | 0.00242 | 0.0069 |
| 7 | `ma_geometry_ext__dist_reg_r2_10` | 0.00229 | 0.0072 |
| 8 | `ma_geometry__dist_min_20` | 0.00225 | 0.0149 |
| 9 | `ma_cross_context__dist_low_w1` | 0.00218 | 0.0012 |
| 10 | `ma_cross_context__dist_high_w2` | 0.00194 | 0.0029 |
| 11 | `ma_cross_context__rvol_ratio_10_50` | 0.00122 | 0.0078 |
| 12 | `ma_cross_context__di_ratio` | 0.00078 | 0.0061 |
| 13 | `ma_cross_context__bars_since_high_w1` | 0.00035 | 0.0169 |
| 14 | `ma_cross_context__break_w1` | 0.00003 | 0.0245 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 3.47 ✅ |
| `ma_geometry__dist_std_20` | 2.96 ✅ |
| `ma_cross_context__di_ratio` | 1.93 ✅ |
| `ma_cross_context__dist_high_w2` | 1.86 ✅ |
| `ma_cross_context__dist_low_w1` | 1.85 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.77 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.69 ✅ |
| `ma_cross_context__vol_x_adx` | 1.48 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.42 ✅ |
| `ma_geometry__dist_acc` | 1.39 ✅ |
| `ma_cross_context__break_w1` | 1.26 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.15 ✅ |
| `ma_geometry__upper_wick` | 1.09 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00721, top_mi=0.0281, max_vif=3.47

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

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)
