# Feature Lab: pp_iota_fa_r36

**Target:** `ma_cross_outcome` {'horizon': 36, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_geometry__dist_min_20` | 0.00876 | 0.0306 |
| 2 | `ma_geometry__body_to_range` | 0.00660 | 0.0377 |
| 3 | `ma_geometry__upper_wick` | 0.00623 | 0.0390 |
| 4 | `ma_geometry__prev_state_len` | 0.00617 | 0.0157 |
| 5 | `ma_cross_context__cusum_net_f` | 0.00594 | 0.0587 |
| 6 | `ma_cross_context__gap_low_w1_m1` | 0.00499 | 0.0516 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.00435 | 0.0240 |
| 8 | `ma_cross_context__natr_14` | 0.00425 | 1.0429 |
| 9 | `ma_cross_context__dist_high_w1` | 0.00377 | 0.0248 |
| 10 | `ma_cross_context__cusum_fill_neg_s` | 0.00285 | 0.0455 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00285 | 0.1139 |
| 12 | `ma_cross_context__cusum_rate_96` | 0.00275 | 0.1062 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00267 | 0.0873 |
| 14 | `ma_geometry_ext__px_above_short_frac_20` | 0.00234 | 0.0146 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 2.45 ✅ |
| `ma_geometry__dist_min_20` | 2.43 ✅ |
| `ma_cross_context__vol_x_adx` | 1.90 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.64 ✅ |
| `ma_cross_context__natr_14` | 1.35 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.34 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.33 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.32 ✅ |
| `ma_geometry__body_to_range` | 1.25 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.24 ✅ |
| `ma_geometry__upper_wick` | 1.22 ✅ |
| `ma_cross_context__cusum_net_f` | 1.19 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.12 ✅ |
| `ma_geometry__prev_state_len` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00876, top_mi=1.0429, max_vif=2.45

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

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_dist_min_20](plots/joint_ma_geometry_dist_min_20.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
