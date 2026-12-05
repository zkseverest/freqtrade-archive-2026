# Feature Lab: t2_aave_slf18_w24

**Target:** `ma_cross_stop_survival` {'horizon': 18, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_plus` | 0.02040 | 0.0331 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.01572 | 0.0115 |
| 3 | `ma_geometry__bar_range` | 0.01499 | 0.0432 |
| 4 | `ma_geometry__dist_lag1` | 0.00699 | 0.0124 |
| 5 | `ma_geometry__lower_wick` | 0.00616 | 0.0090 |
| 6 | `ma_geometry_ext__xlong_slope_20` | 0.00472 | 0.0094 |
| 7 | `ma_geometry__body` | 0.00297 | 0.0000 |
| 8 | `ma_geometry__slope_long_5` | 0.00190 | 0.0131 |
| 9 | `ma_geometry__upper_wick` | 0.00185 | 0.0000 |
| 10 | `ma_geometry__dist_std_20` | 0.00183 | 0.0324 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00107 | 0.0203 |
| 12 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00107 | 0.0113 |
| 13 | `ma_cross_context__di_ratio` | 0.00095 | 0.0094 |
| 14 | `ma_geometry__close_pos_in_bar` | 0.00085 | 0.0303 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 6.66 ⚠️ |
| `ma_cross_context__di_plus` | 5.90 ⚠️ |
| `ma_geometry__body` | 5.25 ⚠️ |
| `ma_geometry__close_pos_in_bar` | 5.00 ✅ |
| `ma_geometry__dist_lag1` | 2.58 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.26 ✅ |
| `ma_geometry__upper_wick` | 2.18 ✅ |
| `ma_geometry__slope_long_5` | 2.15 ✅ |
| `ma_geometry__lower_wick` | 2.07 ✅ |
| `ma_geometry__bar_range` | 2.01 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.78 ✅ |
| `ma_geometry__dist_std_20` | 1.72 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.22 ✅ |
| `ma_cross_context__vol_x_adx` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02040, top_mi=0.0432, max_vif=6.66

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
