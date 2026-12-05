# Feature Lab: pp_dot_ch_mae4

**Target:** `ma_cross_quality` {'horizon': 4, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__bar_range` | 0.01745 | 0.0524 |
| 2 | `ma_cross_context__adx_change_1` | 0.00854 | 0.0306 |
| 3 | `ma_geometry_ext__curv_long_10` | 0.00640 | 0.0000 |
| 4 | `ma_cross_context__range_w1` | 0.00611 | 0.0303 |
| 5 | `ma_geometry_ext__dist_reg_r2_10` | 0.00479 | 0.0235 |
| 6 | `ma_geometry_ext__slope_rank_short_100` | 0.00476 | 0.0018 |
| 7 | `ma_cross_context__atr_change_10` | 0.00437 | 0.0200 |
| 8 | `ma_geometry__prev_state_len` | 0.00421 | 0.0048 |
| 9 | `ma_cross_context__bb_width_20` | 0.00416 | 0.0758 |
| 10 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00410 | 0.0082 |
| 11 | `ma_geometry__lower_wick` | 0.00383 | 0.0246 |
| 12 | `ma_cross_context__cusum_net_s` | 0.00374 | 0.0156 |
| 13 | `ma_geometry__dist_acc` | 0.00361 | 0.0276 |
| 14 | `ma_geometry__dist_z_50` | 0.00359 | 0.0099 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 2.44 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.22 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.97 ✅ |
| `ma_geometry__bar_range` | 1.65 ✅ |
| `ma_cross_context__cusum_net_s` | 1.59 ✅ |
| `ma_cross_context__adx_change_1` | 1.52 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.43 ✅ |
| `ma_geometry__prev_state_len` | 1.41 ✅ |
| `ma_geometry__lower_wick` | 1.40 ✅ |
| `ma_cross_context__atr_change_10` | 1.36 ✅ |
| `ma_cross_context__range_w1` | 1.29 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.23 ✅ |
| `ma_geometry__dist_acc` | 1.18 ✅ |
| `ma_cross_context__bb_width_20` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01745, top_mi=0.0758, max_vif=2.44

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_ext_curv_long_10](plots/joint_ma_geometry_ext_curv_long_10.png)
