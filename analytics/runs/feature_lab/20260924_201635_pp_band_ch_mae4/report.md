# Feature Lab: pp_band_ch_mae4

**Target:** `ma_cross_quality` {'horizon': 4, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__body_to_range` | 0.02821 | 0.0249 |
| 2 | `ma_cross_context__dist_low_m1` | 0.01975 | 0.0102 |
| 3 | `ma_cross_context__vol_x_adx` | 0.01235 | 0.0214 |
| 4 | `ma_geometry__dist_acc` | 0.01142 | 0.0283 |
| 5 | `ma_cross_context__cusum_fill_neg_s` | 0.01097 | 0.0152 |
| 6 | `ma_cross_context__bb_width_20` | 0.00954 | 0.0216 |
| 7 | `ma_geometry__bar_range` | 0.00693 | 0.0000 |
| 8 | `ma_cross_context__rvol_ratio_10_50` | 0.00566 | 0.0043 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00564 | 0.0000 |
| 10 | `ma_geometry__dist_std_20` | 0.00549 | 0.0045 |
| 11 | `ma_geometry__dist_lag5` | 0.00540 | 0.0140 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00526 | 0.0304 |
| 13 | `ma_geometry__slope_short_streak` | 0.00488 | 0.0000 |
| 14 | `ma_geometry__slope_short_10` | 0.00470 | 0.0168 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 2.82 ✅ |
| `ma_geometry__slope_short_streak` | 2.82 ✅ |
| `ma_geometry__slope_short_10` | 1.58 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.50 ✅ |
| `ma_cross_context__bb_width_20` | 1.40 ✅ |
| `ma_cross_context__vol_x_adx` | 1.39 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.39 ✅ |
| `ma_geometry__dist_acc` | 1.29 ✅ |
| `ma_geometry__dist_std_20` | 1.28 ✅ |
| `ma_geometry__bar_range` | 1.18 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.15 ✅ |
| `ma_geometry__body_to_range` | 1.15 ✅ |
| `ma_cross_context__dist_low_m1` | 1.12 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02821, top_mi=0.0304, max_vif=2.82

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)
