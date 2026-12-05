# Feature Lab: pp_near_fa_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02048 | 0.0101 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.00619 | 0.0259 |
| 3 | `ma_geometry__lower_wick` | 0.00583 | 0.0122 |
| 4 | `ma_cross_context__adx_slope_5` | 0.00572 | 0.0024 |
| 5 | `ma_geometry__bar_range` | 0.00566 | 0.0097 |
| 6 | `ma_geometry_ext__px_above_short_frac_20` | 0.00423 | 0.0329 |
| 7 | `ma_cross_context__cusum_fill_neg_s` | 0.00336 | 0.0056 |
| 8 | `ma_geometry_ext__px_vs_mid` | 0.00296 | 0.0000 |
| 9 | `ma_geometry__close_pos_in_bar` | 0.00259 | 0.0089 |
| 10 | `ma_geometry__dist_std_20` | 0.00209 | 0.0008 |
| 11 | `ma_cross_context__range_m1_over_w1` | 0.00207 | 0.0086 |
| 12 | `ma_cross_context__adx_change_1` | 0.00167 | 0.0079 |
| 13 | `ma_geometry__slope_short_streak` | 0.00091 | 0.0154 |
| 14 | `ma_cross_context__squeeze_age` | 0.00072 | 0.0175 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 3.13 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.26 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.83 ✅ |
| `ma_geometry__lower_wick` | 1.61 ✅ |
| `ma_geometry__bar_range` | 1.45 ✅ |
| `ma_cross_context__adx_change_1` | 1.37 ✅ |
| `ma_cross_context__vol_rank_200` | 1.37 ✅ |
| `ma_cross_context__squeeze_age` | 1.37 ✅ |
| `ma_geometry__slope_short_streak` | 1.26 ✅ |
| `ma_cross_context__adx_slope_5` | 1.26 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.23 ✅ |
| `ma_geometry__dist_std_20` | 1.23 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.13 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02048, top_mi=0.0329, max_vif=3.13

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
