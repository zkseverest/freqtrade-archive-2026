# Feature Lab: t3_xrp_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.02576 | 0.0227 |
| 2 | `ma_cross_context__parkinson_20` | 0.02575 | 0.0231 |
| 3 | `ma_geometry__upper_wick` | 0.02179 | 0.0227 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.01974 | 0.0062 |
| 5 | `ma_geometry__efficiency_20` | 0.01562 | 0.0367 |
| 6 | `ma_geometry__dist_std_20` | 0.01183 | 0.0252 |
| 7 | `ma_cross_context__dist_low_w1` | 0.00679 | 0.0304 |
| 8 | `ma_cross_context__dist_high_w2` | 0.00664 | 0.0377 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00586 | 0.0259 |
| 10 | `ma_cross_context__cusum_fill_neg_s` | 0.00514 | 0.0250 |
| 11 | `ma_cross_context__dist_low_w2` | 0.00464 | 0.0665 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00439 | 0.0164 |
| 13 | `ma_geometry_ext__ma_long_env_pos` | 0.00369 | 0.0735 |
| 14 | `ma_geometry__dist_lag5` | 0.00362 | 0.0314 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.77 ✅ |
| `ma_cross_context__parkinson_20` | 4.55 ✅ |
| `ma_cross_context__dist_low_w1` | 3.02 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.22 ✅ |
| `ma_cross_context__dist_low_w2` | 1.97 ✅ |
| `ma_geometry__dist_std_20` | 1.81 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.76 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.75 ✅ |
| `ma_cross_context__vol_x_adx` | 1.67 ✅ |
| `ma_cross_context__dist_high_w2` | 1.50 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.48 ✅ |
| `ma_geometry__dist_lag5` | 1.45 ✅ |
| `ma_geometry__upper_wick` | 1.13 ✅ |
| `ma_geometry__efficiency_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02576, top_mi=0.0735, max_vif=4.77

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
