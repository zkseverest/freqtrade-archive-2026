# Feature Lab: pp_near_ch_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__prev_state_len` | 0.01666 | 0.0337 |
| 2 | `ma_geometry_ext__curv_long_10` | 0.01194 | 0.0020 |
| 3 | `ma_geometry__dist_max_20` | 0.00955 | 0.0031 |
| 4 | `ma_geometry__dist_min_20` | 0.00951 | 0.0000 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00907 | 0.0000 |
| 6 | `ma_cross_context__dist_low_w2` | 0.00883 | 0.0257 |
| 7 | `ma_geometry__body_to_range` | 0.00841 | 0.0129 |
| 8 | `ma_cross_context__bars_since_low_w1` | 0.00795 | 0.0375 |
| 9 | `ma_cross_context__cusum_rate_96` | 0.00578 | 0.0224 |
| 10 | `ma_geometry__bar_range` | 0.00575 | 0.0086 |
| 11 | `ma_geometry__dist_pct` | 0.00555 | 0.0016 |
| 12 | `ma_cross_context__dist_low_w1` | 0.00516 | 0.0089 |
| 13 | `ma_cross_context__dist_high_w1` | 0.00478 | 0.0122 |
| 14 | `ma_geometry_ext__mid_vs_long` | 0.00409 | 0.0193 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__mid_vs_long` | 9.45 ⚠️ |
| `ma_geometry__dist_min_20` | 7.25 ⚠️ |
| `ma_geometry_ext__curv_long_10` | 6.48 ⚠️ |
| `ma_geometry__dist_max_20` | 5.51 ⚠️ |
| `ma_geometry__dist_pct` | 2.68 ✅ |
| `ma_cross_context__dist_low_w1` | 2.53 ✅ |
| `ma_cross_context__dist_high_w1` | 1.94 ✅ |
| `ma_geometry__prev_state_len` | 1.58 ✅ |
| `ma_cross_context__dist_low_w2` | 1.57 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.55 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.47 ✅ |
| `ma_geometry__bar_range` | 1.18 ✅ |
| `ma_geometry__body_to_range` | 1.17 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01666, top_mi=0.0375, max_vif=9.45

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

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)

![joint_ma_geometry_prev_state_len](plots/joint_ma_geometry_prev_state_len.png)
