# Feature Lab: t4_op_ss12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 3.0, 'mode': 'margin', 'clip': 6.0, 'tp_mult': 6.0, 'short': 10, 'long': 40, 'kind': 'ema'}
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
| 1 | `ma_cross_context__adx_28` | 0.02285 | 0.0282 |
| 2 | `ma_cross_context__pos_in_w2` | 0.01223 | 0.0204 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.01177 | 0.0000 |
| 4 | `ma_cross_context__range_w1` | 0.01051 | 0.0756 |
| 5 | `ma_cross_context__cusum_net_s` | 0.00811 | 0.0478 |
| 6 | `ma_geometry_ext__ribbon_width` | 0.00481 | 0.1000 |
| 7 | `ma_geometry__prev_cross_dir` | 0.00439 | 0.0000 |
| 8 | `ma_cross_context__di_minus` | 0.00392 | 0.0473 |
| 9 | `ma_geometry__dist_lag1` | 0.00291 | 0.0000 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00264 | 0.0053 |
| 11 | `ma_geometry__body` | 0.00258 | 0.0000 |
| 12 | `ma_cross_context__di_plus` | 0.00253 | 0.0292 |
| 13 | `ma_cross_context__dist_low_m1` | 0.00251 | 0.0081 |
| 14 | `ma_cross_context__cusum_rate_96` | 0.00133 | 0.0079 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__prev_cross_dir` | 4.59 ✅ |
| `ma_cross_context__dist_high_w1` | 4.41 ✅ |
| `ma_geometry__dist_lag1` | 3.26 ✅ |
| `ma_cross_context__range_w1` | 2.87 ✅ |
| `ma_geometry__body` | 2.49 ✅ |
| `ma_cross_context__di_plus` | 2.44 ✅ |
| `ma_cross_context__cusum_net_s` | 2.39 ✅ |
| `ma_cross_context__di_minus` | 2.19 ✅ |
| `ma_cross_context__adx_28` | 1.93 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.93 ✅ |
| `ma_cross_context__pos_in_w2` | 1.91 ✅ |
| `ma_cross_context__dist_low_m1` | 1.55 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.21 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02285, top_mi=0.1000, max_vif=4.59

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_pos_in_w2](plots/joint_ma_cross_context_pos_in_w2.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
