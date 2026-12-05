# Feature Lab: fn3_SUSHI_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'short': 8, 'long': 34, 'kind': 'ema', 'tp_mult': 6.0}
**Pair:** `SUSHI/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry_ext__bars_to_cross_est` | 0.00889 | 0.0019 |
| 2 | `ma_cross_context__natr_14` | 0.00855 | 0.0061 |
| 3 | `ma_geometry__dist_std_20` | 0.00851 | 0.0206 |
| 4 | `ma_geometry__slope_long_r2_20` | 0.00701 | 0.0270 |
| 5 | `ma_cross_context__dist_low_m1` | 0.00638 | 0.0172 |
| 6 | `ma_cross_context__bars_since_low_w1` | 0.00601 | 0.0099 |
| 7 | `ma_cross_context__range_w1` | 0.00540 | 0.0128 |
| 8 | `ma_geometry__close_pos_in_bar` | 0.00523 | 0.0131 |
| 9 | `ma_geometry__approach_gap` | 0.00394 | 0.0344 |
| 10 | `ma_geometry_ext__slope_short_std_20` | 0.00370 | 0.0086 |
| 11 | `ma_cross_context__pos_in_m1` | 0.00335 | 0.0092 |
| 12 | `ma_geometry_ext__px_vs_xlong` | 0.00292 | 0.0338 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00286 | 0.0441 |
| 14 | `ma_geometry_ext__dist_curv_10` | 0.00282 | 0.0135 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 5.53 ⚠️ |
| `ma_cross_context__pos_in_m1` | 3.51 ✅ |
| `ma_geometry_ext__dist_curv_10` | 3.50 ✅ |
| `ma_cross_context__dist_low_m1` | 2.42 ✅ |
| `ma_geometry__dist_std_20` | 1.87 ✅ |
| `ma_cross_context__range_w1` | 1.84 ✅ |
| `ma_geometry__approach_gap` | 1.78 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.75 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.50 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.41 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.37 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.19 ✅ |
| `ma_cross_context__natr_14` | 1.15 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00889, top_mi=0.0441, max_vif=5.53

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

![joint_ma_cross_context_natr_14](plots/joint_ma_cross_context_natr_14.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)
