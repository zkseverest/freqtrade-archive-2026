# Feature Lab: pp_near_fa_tp36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__range_w1` | 0.01836 | 0.0125 |
| 2 | `ma_geometry_ext__px_above_short_frac_20` | 0.01052 | 0.0459 |
| 3 | `ma_cross_context__range_m1_over_w1` | 0.00976 | 0.0149 |
| 4 | `ma_cross_context__atr_change_10` | 0.00926 | 0.0075 |
| 5 | `ma_cross_context__dist_low_m1` | 0.00633 | 0.0024 |
| 6 | `ma_geometry__dist_lag5` | 0.00592 | 0.0136 |
| 7 | `ma_cross_context__dist_high_w2` | 0.00396 | 0.0112 |
| 8 | `ma_geometry__dist_std_20` | 0.00375 | 0.0000 |
| 9 | `ma_geometry__slope_long_10` | 0.00349 | 0.0071 |
| 10 | `ma_geometry__prev_state_len` | 0.00322 | 0.0039 |
| 11 | `ma_cross_context__adx_14` | 0.00259 | 0.0033 |
| 12 | `ma_geometry__dist_pct` | 0.00243 | 0.0000 |
| 13 | `ma_geometry_ext__slope_short_std_20` | 0.00223 | 0.0094 |
| 14 | `ma_cross_context__atr_ratio_7_28` | 0.00216 | 0.0083 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_10` | 9.02 ⚠️ |
| `ma_geometry__dist_lag5` | 7.25 ⚠️ |
| `ma_cross_context__atr_change_10` | 3.48 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 3.08 ✅ |
| `ma_geometry__dist_std_20` | 3.07 ✅ |
| `ma_cross_context__range_w1` | 2.87 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.79 ✅ |
| `ma_cross_context__dist_high_w2` | 2.54 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.88 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.78 ✅ |
| `ma_cross_context__dist_low_m1` | 1.72 ✅ |
| `ma_cross_context__adx_14` | 1.67 ✅ |
| `ma_geometry__dist_pct` | 1.43 ✅ |
| `ma_geometry__prev_state_len` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01836, top_mi=0.0459, max_vif=9.02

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

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)
