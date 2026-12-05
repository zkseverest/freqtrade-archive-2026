# Feature Lab: pp_iota_fa_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_std_20` | 0.02224 | 0.0000 |
| 2 | `ma_cross_context__gap_low_w1_m1` | 0.01088 | 0.0174 |
| 3 | `ma_cross_context__dist_low_w1` | 0.01034 | 0.0335 |
| 4 | `ma_cross_context__adx_slope_5` | 0.01008 | 0.0554 |
| 5 | `ma_cross_context__natr_14` | 0.00978 | 2.9376 |
| 6 | `ma_geometry__slope_long_20` | 0.00898 | 0.0427 |
| 7 | `ma_geometry_ext__slope_short_std_20` | 0.00746 | 0.0352 |
| 8 | `ma_cross_context__cusum_net_f` | 0.00541 | 0.0517 |
| 9 | `ma_cross_context__dist_low_w2` | 0.00497 | 0.0125 |
| 10 | `ma_cross_context__cusum_fill_neg_f` | 0.00470 | 0.0225 |
| 11 | `ma_cross_context__cusum_fill_neg_s` | 0.00425 | 0.0446 |
| 12 | `ma_geometry_ext__px_vs_mid` | 0.00366 | 0.0572 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00349 | 0.0602 |
| 14 | `ma_cross_context__squeeze_age` | 0.00299 | 0.0616 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w1` | 3.37 ✅ |
| `ma_cross_context__dist_low_w2` | 2.90 ✅ |
| `ma_cross_context__cusum_net_f` | 2.89 ✅ |
| `ma_geometry__dist_std_20` | 2.62 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 2.60 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.52 ✅ |
| `ma_geometry_ext__px_vs_mid` | 2.19 ✅ |
| `ma_geometry__slope_long_20` | 1.92 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.67 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.65 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.45 ✅ |
| `ma_cross_context__squeeze_age` | 1.30 ✅ |
| `ma_cross_context__adx_slope_5` | 1.18 ✅ |
| `ma_cross_context__natr_14` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02224, top_mi=2.9376, max_vif=3.37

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

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
