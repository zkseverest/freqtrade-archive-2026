# Feature Lab: t2_aave_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__range_m1_over_w1` | 0.00937 | 0.0312 |
| 2 | `ma_cross_context__cusum_net_s` | 0.00804 | 0.0109 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.00582 | 0.0066 |
| 4 | `ma_geometry__slope_long_5` | 0.00509 | 0.0313 |
| 5 | `ma_cross_context__gap_low_w1_m1` | 0.00401 | 0.0046 |
| 6 | `ma_cross_context__bars_since_low_w1` | 0.00355 | 0.0337 |
| 7 | `ma_cross_context__bars_since_high_w1` | 0.00311 | 0.0060 |
| 8 | `ma_cross_context__cusum_net_f` | 0.00299 | 0.0395 |
| 9 | `ma_cross_context__dist_low_w2` | 0.00211 | 0.0190 |
| 10 | `ma_cross_context__di_plus` | 0.00171 | 0.0233 |
| 11 | `ma_geometry__dist` | 0.00087 | 0.0000 |
| 12 | `ma_cross_context__cusum_last_sign_s` | 0.00070 | 0.0260 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00069 | 0.0125 |
| 14 | `ma_cross_context__di_minus` | 0.00068 | 0.0335 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 2.97 ✅ |
| `ma_geometry__dist` | 2.93 ✅ |
| `ma_cross_context__di_plus` | 2.04 ✅ |
| `ma_cross_context__di_minus` | 2.00 ✅ |
| `ma_cross_context__cusum_last_sign_s` | 1.81 ✅ |
| `ma_geometry__slope_long_5` | 1.79 ✅ |
| `ma_cross_context__dist_low_w2` | 1.65 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.54 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.51 ✅ |
| `ma_cross_context__cusum_net_f` | 1.47 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.47 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.42 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.33 ✅ |
| `ma_cross_context__adx_rank_200` | 1.25 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00937, top_mi=0.0395, max_vif=2.97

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

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
