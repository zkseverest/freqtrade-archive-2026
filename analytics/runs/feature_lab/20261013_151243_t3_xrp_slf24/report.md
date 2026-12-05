# Feature Lab: t3_xrp_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.02744 | 0.0103 |
| 2 | `ma_cross_context__adx_fast_slow` | 0.00809 | 0.0155 |
| 3 | `ma_cross_context__gap_high_w1_m1` | 0.00681 | 0.0087 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.00594 | 0.0149 |
| 5 | `ma_geometry__dist_acc` | 0.00540 | 0.0039 |
| 6 | `ma_geometry__body_to_range` | 0.00528 | 0.0023 |
| 7 | `ma_geometry__efficiency_20` | 0.00434 | 0.0185 |
| 8 | `ma_cross_context__atr_change_10` | 0.00395 | 0.0107 |
| 9 | `ma_geometry_ext__px_vs_mid` | 0.00391 | 0.0000 |
| 10 | `ma_geometry_ext__xlong_slope_20` | 0.00336 | 0.0319 |
| 11 | `ma_cross_context__range_w1` | 0.00311 | 0.0138 |
| 12 | `ma_cross_context__cusum_rate_96` | 0.00210 | 0.0356 |
| 13 | `ma_cross_context__adx_slope_5` | 0.00177 | 0.0132 |
| 14 | `ma_geometry__bar_above_long` | 0.00127 | 0.0130 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 3.77 ✅ |
| `ma_geometry__bar_above_long` | 3.25 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.47 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.43 ✅ |
| `ma_cross_context__atr_change_10` | 1.41 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.39 ✅ |
| `ma_geometry__dist_acc` | 1.38 ✅ |
| `ma_cross_context__range_w1` | 1.34 ✅ |
| `ma_cross_context__adx_slope_5` | 1.33 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.30 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.29 ✅ |
| `ma_cross_context__parkinson_20` | 1.25 ✅ |
| `ma_geometry__efficiency_20` | 1.15 ✅ |
| `ma_geometry__body_to_range` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02744, top_mi=0.0356, max_vif=3.77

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

![joint_ma_cross_context_adx_fast_slow](plots/joint_ma_cross_context_adx_fast_slow.png)

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
