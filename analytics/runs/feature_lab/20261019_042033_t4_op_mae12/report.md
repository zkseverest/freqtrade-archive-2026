# Feature Lab: t4_op_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_28` | 0.03805 | 0.0237 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.02323 | 0.0967 |
| 3 | `ma_cross_context__adx_14` | 0.01233 | 0.0000 |
| 4 | `ma_cross_context__cusum_net_s` | 0.01077 | 0.0460 |
| 5 | `ma_geometry__body_to_range` | 0.01069 | 0.0192 |
| 6 | `ma_geometry_ext__curv_long_10` | 0.00856 | 0.0216 |
| 7 | `ma_geometry__dist_lag1` | 0.00802 | 0.0000 |
| 8 | `ma_cross_context__range_w1` | 0.00766 | 0.0709 |
| 9 | `ma_cross_context__pos_in_w2` | 0.00745 | 0.0186 |
| 10 | `ma_geometry__slope_long_r2_20` | 0.00693 | 0.0000 |
| 11 | `ma_geometry__dist_min_20` | 0.00576 | 0.0110 |
| 12 | `ma_cross_context__di_minus` | 0.00542 | 0.0500 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00466 | 0.0016 |
| 14 | `ma_geometry__body` | 0.00326 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 6.05 ⚠️ |
| `ma_geometry_ext__curv_long_10` | 4.13 ✅ |
| `ma_geometry__dist_lag1` | 2.92 ✅ |
| `ma_cross_context__adx_28` | 2.81 ✅ |
| `ma_geometry__body` | 2.31 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.14 ✅ |
| `ma_cross_context__di_minus` | 2.13 ✅ |
| `ma_cross_context__adx_14` | 2.10 ✅ |
| `ma_cross_context__pos_in_w2` | 2.08 ✅ |
| `ma_cross_context__cusum_net_s` | 1.74 ✅ |
| `ma_cross_context__range_w1` | 1.49 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.11 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.09 ✅ |
| `ma_geometry__body_to_range` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03805, top_mi=0.0967, max_vif=6.05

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
