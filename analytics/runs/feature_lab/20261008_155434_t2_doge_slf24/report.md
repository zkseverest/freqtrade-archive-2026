# Feature Lab: t2_doge_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__upper_wick` | 0.02167 | 0.0000 |
| 2 | `ma_cross_context__parkinson_20` | 0.01835 | 0.0215 |
| 3 | `ma_geometry_ext__bars_to_cross_est` | 0.01787 | 0.0062 |
| 4 | `ma_geometry__efficiency_20` | 0.01555 | 0.0187 |
| 5 | `ma_cross_context__dist_low_w2` | 0.01330 | 0.0235 |
| 6 | `ma_cross_context__bb_width_20` | 0.01279 | 0.0235 |
| 7 | `ma_cross_context__adx_14` | 0.01011 | 0.0219 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00913 | 0.0160 |
| 9 | `ma_cross_context__cusum_fill_neg_f` | 0.00780 | 0.0117 |
| 10 | `ma_geometry_ext__slope_rank_short_100` | 0.00763 | 0.0256 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00694 | 0.0120 |
| 12 | `ma_geometry_ext__px_above_short_frac_20` | 0.00561 | 0.0178 |
| 13 | `ma_cross_context__vol_rank_200` | 0.00461 | 0.0287 |
| 14 | `ma_cross_context__adx_fast_slow` | 0.00343 | 0.0074 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.92 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.87 ⚠️ |
| `ma_cross_context__vol_x_adx` | 3.79 ✅ |
| `ma_cross_context__vol_rank_200` | 2.85 ✅ |
| `ma_cross_context__adx_14` | 2.15 ✅ |
| `ma_cross_context__dist_high_w2` | 1.47 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.39 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 1.26 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.20 ✅ |
| `ma_cross_context__dist_low_w2` | 1.17 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.12 ✅ |
| `ma_geometry__upper_wick` | 1.07 ✅ |
| `ma_geometry__efficiency_20` | 1.06 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02167, top_mi=0.0287, max_vif=5.92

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
