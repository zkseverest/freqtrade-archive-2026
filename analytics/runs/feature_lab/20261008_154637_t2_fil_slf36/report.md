# Feature Lab: t2_fil_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 10, 'long': 50, 'kind': 'wma'}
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
| 1 | `ma_geometry_ext__bars_to_cross_est` | 0.01359 | 0.0525 |
| 2 | `ma_geometry_ext__px_vs_xlong` | 0.00858 | 0.0216 |
| 3 | `ma_cross_context__dist_low_m1` | 0.00752 | 0.0087 |
| 4 | `ma_geometry__slope_long_20` | 0.00652 | 0.0263 |
| 5 | `ma_cross_context__cusum_net_f` | 0.00638 | 0.0388 |
| 6 | `ma_geometry__lower_wick` | 0.00629 | 0.0000 |
| 7 | `ma_geometry_ext__dist_reg_r2_10` | 0.00590 | 0.0243 |
| 8 | `ma_geometry__close_pos_in_bar` | 0.00546 | 0.0000 |
| 9 | `ma_geometry__slope_short_streak` | 0.00541 | 0.0054 |
| 10 | `ma_geometry__body` | 0.00387 | 0.0094 |
| 11 | `ma_geometry__px_vs_long_pct` | 0.00383 | 0.0100 |
| 12 | `ma_cross_context__range_w1` | 0.00372 | 0.0160 |
| 13 | `ma_geometry_ext__slope_short_std_20` | 0.00297 | 0.0181 |
| 14 | `ma_cross_context__cusum_fill_pos_f` | 0.00274 | 0.0399 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 4.73 ✅ |
| `ma_geometry__slope_long_20` | 4.70 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 4.39 ✅ |
| `ma_geometry__px_vs_long_pct` | 3.33 ✅ |
| `ma_cross_context__cusum_net_f` | 3.03 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.95 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 2.83 ✅ |
| `ma_geometry__slope_short_streak` | 2.72 ✅ |
| `ma_geometry__lower_wick` | 1.75 ✅ |
| `ma_cross_context__range_w1` | 1.43 ✅ |
| `ma_cross_context__dist_low_m1` | 1.34 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.11 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.10 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01359, top_mi=0.0525, max_vif=4.73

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)

![joint_ma_geometry_ext_px_vs_xlong](plots/joint_ma_geometry_ext_px_vs_xlong.png)
