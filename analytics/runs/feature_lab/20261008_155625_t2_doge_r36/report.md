# Feature Lab: t2_doge_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_20` | 0.01589 | 0.2732 |
| 2 | `ma_geometry__slope_long_3` | 0.01090 | 0.0182 |
| 3 | `ma_cross_context__dist_low_w2` | 0.00932 | 0.0422 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.00909 | 0.0000 |
| 5 | `ma_cross_context__bb_width_rank_200` | 0.00796 | 0.0981 |
| 6 | `ma_cross_context__cusum_rate_96` | 0.00721 | 0.0277 |
| 7 | `ma_cross_context__adx_14` | 0.00555 | 0.0597 |
| 8 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00351 | 0.0018 |
| 9 | `ma_cross_context__di_plus` | 0.00316 | 0.0092 |
| 10 | `ma_cross_context__parkinson_20` | 0.00311 | 0.4012 |
| 11 | `ma_geometry__dist_z_50` | 0.00281 | 0.0281 |
| 12 | `ma_cross_context__adx_rank_200` | 0.00268 | 0.0579 |
| 13 | `ma_cross_context__vol_x_adx` | 0.00187 | 0.0843 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00109 | 0.0462 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 7.50 ⚠️ |
| `ma_cross_context__parkinson_20` | 6.11 ⚠️ |
| `ma_cross_context__adx_rank_200` | 4.41 ✅ |
| `ma_cross_context__vol_x_adx` | 4.40 ✅ |
| `ma_cross_context__adx_14` | 4.13 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.24 ✅ |
| `ma_cross_context__di_plus` | 1.82 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.81 ✅ |
| `ma_geometry__slope_long_3` | 1.67 ✅ |
| `ma_geometry__dist_z_50` | 1.63 ✅ |
| `ma_cross_context__dist_low_w2` | 1.56 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.44 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.14 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01589, top_mi=0.4012, max_vif=7.50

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_slope_long_3](plots/joint_ma_geometry_slope_long_3.png)
