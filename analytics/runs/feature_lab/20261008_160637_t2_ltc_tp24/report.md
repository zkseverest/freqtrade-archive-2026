# Feature Lab: t2_ltc_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `LTC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__adx_14` | 0.02343 | 0.0192 |
| 2 | `ma_cross_context__dist_high_w2` | 0.02180 | 0.0078 |
| 3 | `ma_cross_context__adx_rank_200` | 0.00891 | 0.0178 |
| 4 | `ma_cross_context__parkinson_20` | 0.00857 | 0.0026 |
| 5 | `ma_cross_context__cusum_align_f_s` | 0.00761 | 0.0057 |
| 6 | `ma_geometry__slope_long_3` | 0.00524 | 0.0145 |
| 7 | `ma_cross_context__range_m1_over_w1` | 0.00496 | 0.0129 |
| 8 | `ma_cross_context__cusum_bars_since_f` | 0.00425 | 0.0033 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00376 | 0.0048 |
| 10 | `ma_cross_context__adx_change_1` | 0.00341 | 0.0169 |
| 11 | `ma_geometry__lower_wick` | 0.00333 | 0.0000 |
| 12 | `ma_geometry_ext__slope_rank_short_100` | 0.00327 | 0.0252 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00298 | 0.0119 |
| 14 | `ma_geometry__dist_z_50` | 0.00206 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 4.38 ✅ |
| `ma_cross_context__adx_rank_200` | 3.61 ✅ |
| `ma_geometry__dist_z_50` | 2.79 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.72 ✅ |
| `ma_cross_context__dist_high_w2` | 2.18 ✅ |
| `ma_geometry__slope_long_3` | 2.04 ✅ |
| `ma_cross_context__adx_change_1` | 1.61 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.47 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.38 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.35 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.19 ✅ |
| `ma_geometry__lower_wick` | 1.18 ✅ |
| `ma_cross_context__parkinson_20` | 1.18 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02343, top_mi=0.0252, max_vif=4.38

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_adx_rank_200](plots/joint_ma_cross_context_adx_rank_200.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)
