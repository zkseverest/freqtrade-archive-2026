# Feature Lab: pp_bch_ch_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__atr_change_10` | 0.00949 | 0.0435 |
| 2 | `ma_cross_context__expansion_age` | 0.00619 | 0.0079 |
| 3 | `ma_cross_context__range_m1_over_w1` | 0.00580 | 0.0521 |
| 4 | `ma_geometry__slope_long_10` | 0.00536 | 0.0351 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00453 | 0.0033 |
| 6 | `ma_cross_context__pos_in_m1` | 0.00438 | 0.0092 |
| 7 | `ma_cross_context__bars_since_low_w1` | 0.00401 | 0.0190 |
| 8 | `ma_geometry__dist_max_20` | 0.00352 | 0.0399 |
| 9 | `ma_geometry_ext__xlong_slope_20` | 0.00346 | 0.0145 |
| 10 | `ma_cross_context__rvol_ratio_10_50` | 0.00306 | 0.0407 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00302 | 0.0151 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00264 | 0.0697 |
| 13 | `ma_geometry_ext__px_vs_mid` | 0.00232 | 0.0118 |
| 14 | `ma_cross_context__cusum_net_s` | 0.00231 | 0.0099 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__xlong_slope_20` | 5.16 ⚠️ |
| `ma_geometry__dist_max_20` | 3.18 ✅ |
| `ma_cross_context__dist_high_w2` | 2.48 ✅ |
| `ma_geometry__slope_long_10` | 2.42 ✅ |
| `ma_geometry_ext__px_vs_mid` | 2.19 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.06 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.02 ✅ |
| `ma_cross_context__atr_change_10` | 1.99 ✅ |
| `ma_cross_context__pos_in_m1` | 1.95 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.89 ✅ |
| `ma_cross_context__cusum_net_s` | 1.83 ✅ |
| `ma_cross_context__expansion_age` | 1.41 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.39 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00949, top_mi=0.0697, max_vif=5.16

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_expansion_age](plots/joint_ma_cross_context_expansion_age.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)
