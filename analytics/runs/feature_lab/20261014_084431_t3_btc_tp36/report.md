# Feature Lab: t3_btc_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `BTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.03478 | 0.0455 |
| 2 | `ma_cross_context__adx_slope_5` | 0.01921 | 0.0234 |
| 3 | `ma_geometry__dist_max_20` | 0.01023 | 0.0000 |
| 4 | `ma_cross_context__bb_width_20` | 0.00980 | 0.0240 |
| 5 | `ma_geometry__slope_long_20` | 0.00848 | 0.0058 |
| 6 | `ma_geometry_ext__bars_to_cross_est` | 0.00717 | 0.0129 |
| 7 | `ma_geometry__dist_lag5` | 0.00655 | 0.0000 |
| 8 | `ma_cross_context__dist_high_w2` | 0.00530 | 0.0114 |
| 9 | `ma_geometry__slope_long_r2_20` | 0.00462 | 0.0058 |
| 10 | `ma_geometry_ext__px_above_short_frac_20` | 0.00450 | 0.0003 |
| 11 | `ma_geometry__body` | 0.00396 | 0.0184 |
| 12 | `ma_geometry__prev_state_len` | 0.00289 | 0.0367 |
| 13 | `ma_cross_context__atr_change_10` | 0.00289 | 0.0066 |
| 14 | `ma_cross_context__adx_14` | 0.00227 | 0.0090 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 6.18 ⚠️ |
| `ma_geometry__dist_max_20` | 5.01 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.78 ✅ |
| `ma_geometry__slope_long_20` | 4.04 ✅ |
| `ma_geometry__dist_lag5` | 2.51 ✅ |
| `ma_cross_context__dist_high_w2` | 1.99 ✅ |
| `ma_cross_context__adx_14` | 1.92 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.84 ✅ |
| `ma_geometry__prev_state_len` | 1.24 ✅ |
| `ma_cross_context__atr_change_10` | 1.23 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.15 ✅ |
| `ma_geometry__body` | 1.14 ✅ |
| `ma_cross_context__adx_slope_5` | 1.13 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03478, top_mi=0.0455, max_vif=6.18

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
