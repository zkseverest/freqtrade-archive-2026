# Feature Lab: pp_near_fa_mae4

**Target:** `ma_cross_quality` {'horizon': 4, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w1` | 0.01398 | 0.0054 |
| 2 | `ma_cross_context__dist_low_w2` | 0.01029 | 0.0199 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.00789 | 0.0244 |
| 4 | `ma_geometry__slope_long_10` | 0.00632 | 0.0000 |
| 5 | `ma_geometry__upper_wick` | 0.00525 | 0.0000 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00426 | 0.0000 |
| 7 | `ma_geometry__dist_pct` | 0.00369 | 0.0010 |
| 8 | `ma_geometry__lower_wick` | 0.00359 | 0.0057 |
| 9 | `ma_cross_context__adx_change_1` | 0.00320 | 0.0242 |
| 10 | `ma_cross_context__bb_pos_20` | 0.00256 | 0.0442 |
| 11 | `ma_geometry_ext__mid_vs_long` | 0.00246 | 0.0223 |
| 12 | `ma_cross_context__cusum_net_f` | 0.00198 | 0.0057 |
| 13 | `ma_geometry__slope_short_10` | 0.00187 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__mid_vs_long` | 7.18 ⚠️ |
| `ma_geometry__slope_long_10` | 4.39 ✅ |
| `ma_geometry__slope_short_10` | 3.55 ✅ |
| `ma_cross_context__bb_pos_20` | 2.66 ✅ |
| `ma_geometry__dist_pct` | 2.58 ✅ |
| `ma_cross_context__dist_low_w1` | 2.53 ✅ |
| `ma_cross_context__dist_low_w2` | 2.03 ✅ |
| `ma_cross_context__cusum_net_f` | 1.37 ✅ |
| `ma_cross_context__adx_change_1` | 1.12 ✅ |
| `ma_geometry__lower_wick` | 1.10 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.09 ✅ |
| `ma_geometry__upper_wick` | 1.06 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01398, top_mi=0.0442, max_vif=7.18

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

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
