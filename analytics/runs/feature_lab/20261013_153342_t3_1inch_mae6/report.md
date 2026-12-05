# Feature Lab: t3_1inch_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `1INCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__upper_wick` | 0.02394 | 0.0312 |
| 2 | `ma_cross_context__cusum_fill_neg_f` | 0.02046 | 0.0445 |
| 3 | `ma_cross_context__cusum_fill_neg_s` | 0.01751 | 0.0362 |
| 4 | `ma_cross_context__parkinson_20` | 0.01571 | 0.0446 |
| 5 | `ma_cross_context__cusum_flips_96` | 0.01146 | 0.0014 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.01034 | 0.0052 |
| 7 | `ma_cross_context__di_plus` | 0.01034 | 0.0535 |
| 8 | `ma_geometry_ext__bars_to_cross_est` | 0.00799 | 0.0155 |
| 9 | `ma_geometry__slope_short_streak` | 0.00731 | 0.0000 |
| 10 | `ma_geometry__slope_long_10` | 0.00698 | 0.0680 |
| 11 | `ma_geometry_ext__slope_short_std_20` | 0.00656 | 0.0157 |
| 12 | `ma_cross_context__adx_change_1` | 0.00649 | 0.0062 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00607 | 0.0215 |
| 14 | `ma_geometry_ext__mid_vs_long` | 0.00593 | 0.0048 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__mid_vs_long` | 2.83 ✅ |
| `ma_geometry__slope_short_streak` | 2.61 ✅ |
| `ma_geometry__slope_long_10` | 1.66 ✅ |
| `ma_cross_context__di_plus` | 1.56 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.42 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.38 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.24 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.19 ✅ |
| `ma_geometry__upper_wick` | 1.14 ✅ |
| `ma_cross_context__adx_change_1` | 1.13 ✅ |
| `ma_cross_context__parkinson_20` | 1.09 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.05 ✅ |
| `ma_cross_context__cusum_flips_96` | 1.05 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02394, top_mi=0.0680, max_vif=2.83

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

![joint_ma_cross_context_cusum_fill_neg_f](plots/joint_ma_cross_context_cusum_fill_neg_f.png)

![joint_ma_cross_context_cusum_fill_neg_s](plots/joint_ma_cross_context_cusum_fill_neg_s.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
