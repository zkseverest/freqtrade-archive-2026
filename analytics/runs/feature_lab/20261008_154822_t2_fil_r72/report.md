# Feature Lab: t2_fil_r72

**Target:** `ma_cross_outcome` {'horizon': 72, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `FIL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__adx_14` | 0.01380 | 0.0361 |
| 2 | `ma_geometry__body_to_range` | 0.01328 | 0.0433 |
| 3 | `ma_geometry__dist_max_20` | 0.01270 | 0.0094 |
| 4 | `ma_cross_context__atr_change_10` | 0.00532 | 0.0282 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00458 | 0.0192 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00358 | 0.0846 |
| 7 | `ma_cross_context__adx_fast_slow` | 0.00314 | 0.0146 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00309 | 0.0978 |
| 9 | `ma_cross_context__bars_since_low_w1` | 0.00275 | 0.0331 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00275 | 0.0210 |
| 11 | `ma_geometry__dist_z_50` | 0.00254 | 0.0203 |
| 12 | `ma_geometry__prev_state_len` | 0.00235 | 0.0092 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00176 | 0.0347 |
| 14 | `ma_cross_context__adx_change_1` | 0.00157 | 0.0084 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.77 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.71 ✅ |
| `ma_geometry__dist_max_20` | 2.41 ✅ |
| `ma_geometry__dist_z_50` | 2.40 ✅ |
| `ma_cross_context__adx_14` | 1.73 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.61 ✅ |
| `ma_cross_context__atr_change_10` | 1.51 ✅ |
| `ma_cross_context__adx_change_1` | 1.43 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.32 ✅ |
| `ma_geometry__prev_state_len` | 1.25 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.22 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.17 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.16 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01380, top_mi=0.0978, max_vif=2.77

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

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
