# Feature Lab: t3_btc_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__adx_14` | 0.02617 | 0.0109 |
| 2 | `ma_cross_context__adx_slope_5` | 0.01100 | 0.0282 |
| 3 | `ma_geometry__dist_max_20` | 0.00575 | 0.0530 |
| 4 | `ma_geometry_ext__bars_to_cross_est` | 0.00430 | 0.0287 |
| 5 | `ma_cross_context__dist_low_w2` | 0.00318 | 0.0040 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00258 | 0.0696 |
| 7 | `ma_geometry__body_to_range` | 0.00249 | 0.0395 |
| 8 | `ma_geometry__approach_gap` | 0.00247 | 0.0058 |
| 9 | `ma_cross_context__cusum_fill_neg_f` | 0.00245 | 0.0288 |
| 10 | `ma_geometry_ext__xlong_slope_20` | 0.00240 | 0.0128 |
| 11 | `ma_geometry__prev_state_len` | 0.00228 | 0.0000 |
| 12 | `ma_geometry__dist_std_20` | 0.00228 | 0.0335 |
| 13 | `ma_geometry__lower_wick` | 0.00146 | 0.0052 |
| 14 | `ma_cross_context__dist_high_w2` | 0.00122 | 0.0144 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 3.18 ✅ |
| `ma_cross_context__vol_x_adx` | 2.85 ✅ |
| `ma_geometry__approach_gap` | 2.57 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 2.35 ✅ |
| `ma_geometry__dist_std_20` | 1.75 ✅ |
| `ma_cross_context__dist_high_w2` | 1.48 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.48 ✅ |
| `ma_geometry__dist_max_20` | 1.45 ✅ |
| `ma_cross_context__dist_low_w2` | 1.32 ✅ |
| `ma_geometry__prev_state_len` | 1.16 ✅ |
| `ma_cross_context__adx_slope_5` | 1.16 ✅ |
| `ma_geometry__lower_wick` | 1.15 ✅ |
| `ma_geometry__body_to_range` | 1.14 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02617, top_mi=0.0696, max_vif=3.18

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
