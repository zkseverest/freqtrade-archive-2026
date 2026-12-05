# Feature Lab: t3_1000shib_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `1000SHIB/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__lower_wick` | 0.01356 | 0.0099 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01343 | 0.0091 |
| 3 | `ma_geometry__bar_range` | 0.00929 | 0.0088 |
| 4 | `ma_geometry__px_vs_long_pct` | 0.00655 | 0.0355 |
| 5 | `ma_geometry_ext__curv_long_10` | 0.00635 | 0.0189 |
| 6 | `ma_cross_context__gap_low_w1_m1` | 0.00512 | 0.0125 |
| 7 | `ma_geometry_ext__slope_short_std_20` | 0.00433 | 0.0212 |
| 8 | `ma_geometry_ext__ribbon_order` | 0.00409 | 0.0305 |
| 9 | `ma_cross_context__bb_width_20` | 0.00277 | 0.2454 |
| 10 | `ma_cross_context__adx_14` | 0.00240 | 0.0327 |
| 11 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00220 | 0.0179 |
| 12 | `ma_cross_context__di_agree_dir` | 0.00158 | 0.0165 |
| 13 | `ma_cross_context__gap_high_w1_m1` | 0.00135 | 0.0865 |
| 14 | `ma_cross_context__cusum_last_sign_s` | 0.00059 | 0.0094 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ribbon_order` | 1.69 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.58 ✅ |
| `ma_cross_context__bb_width_20` | 1.48 ✅ |
| `ma_geometry__bar_range` | 1.45 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.39 ✅ |
| `ma_geometry__lower_wick` | 1.39 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.35 ✅ |
| `ma_cross_context__adx_14` | 1.31 ✅ |
| `ma_cross_context__di_agree_dir` | 1.22 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.21 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.19 ✅ |
| `ma_geometry__px_vs_long_pct` | 1.19 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.18 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01356, top_mi=0.2454, max_vif=1.69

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
