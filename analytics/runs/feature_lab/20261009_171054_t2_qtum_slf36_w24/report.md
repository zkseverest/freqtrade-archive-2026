# Feature Lab: t2_qtum_slf36_w24

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 3.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `QTUM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_acc` | 0.01591 | 0.0000 |
| 2 | `ma_geometry__upper_wick` | 0.01226 | 0.0000 |
| 3 | `ma_cross_context__adx_fast_slow` | 0.00881 | 0.0114 |
| 4 | `ma_geometry_ext__px_vs_xlong` | 0.00866 | 0.0000 |
| 5 | `ma_cross_context__dist_high_m1` | 0.00544 | 0.0272 |
| 6 | `ma_cross_context__di_plus` | 0.00388 | 0.0070 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00363 | 0.0061 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00309 | 0.0000 |
| 9 | `ma_geometry_ext__xlong_slope_20` | 0.00258 | 0.0197 |
| 10 | `ma_geometry__dist_min_20` | 0.00203 | 0.0000 |
| 11 | `ma_geometry__slope_short_streak` | 0.00178 | 0.0000 |
| 12 | `ma_geometry__bar_above_long` | 0.00162 | 0.0122 |
| 13 | `ma_geometry__dist_pct_rank_200` | 0.00142 | 0.0000 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00135 | 0.0137 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 8.94 ⚠️ |
| `ma_geometry__dist_min_20` | 4.19 ✅ |
| `ma_geometry__bar_above_long` | 2.74 ✅ |
| `ma_cross_context__di_plus` | 2.34 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.26 ✅ |
| `ma_cross_context__dist_low_w1` | 2.19 ✅ |
| `ma_geometry__dist_acc` | 1.70 ✅ |
| `ma_cross_context__dist_high_m1` | 1.61 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.60 ✅ |
| `ma_geometry__slope_short_streak` | 1.45 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.45 ✅ |
| `ma_geometry__upper_wick` | 1.13 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.11 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01591, top_mi=0.0272, max_vif=8.94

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

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
