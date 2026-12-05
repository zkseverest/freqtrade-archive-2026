# Feature Lab: t2_doge_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 2.0, 'tp_mult': 8.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `DOGE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__cusum_bars_since_s` | 0.02047 | 0.0585 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.01072 | 0.0418 |
| 3 | `ma_geometry_ext__slope_rank_short_100` | 0.00949 | 0.0918 |
| 4 | `ma_cross_context__parkinson_20` | 0.00788 | 0.4143 |
| 5 | `ma_cross_context__cusum_net_f` | 0.00768 | 0.0289 |
| 6 | `ma_cross_context__dist_low_w2` | 0.00716 | 0.0569 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00680 | 0.0235 |
| 8 | `ma_geometry_ext__ribbon_order` | 0.00533 | 0.0220 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00490 | 0.0492 |
| 10 | `ma_cross_context__range_w1` | 0.00451 | 0.0423 |
| 11 | `ma_geometry_ext__ma_long_env_pos` | 0.00357 | 0.0275 |
| 12 | `ma_geometry_ext__px_vs_mid` | 0.00234 | 0.0151 |
| 13 | `ma_cross_context__cusum_rate_96` | 0.00217 | 0.0784 |
| 14 | `ma_geometry_ext__dist_reg_r2_10` | 0.00178 | 0.0194 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 9.40 ⚠️ |
| `ma_geometry_ext__ma_long_env_pos` | 5.64 ⚠️ |
| `ma_geometry_ext__slope_rank_short_100` | 4.94 ✅ |
| `ma_cross_context__range_w1` | 2.67 ✅ |
| `ma_cross_context__dist_low_w2` | 2.33 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.17 ✅ |
| `ma_cross_context__cusum_net_s` | 1.91 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.80 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.73 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.56 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.34 ✅ |
| `ma_cross_context__parkinson_20` | 1.30 ✅ |
| `ma_cross_context__cusum_net_f` | 1.25 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02047, top_mi=0.4143, max_vif=9.40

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

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)

![joint_ma_geometry_ext_slope_rank_short_100](plots/joint_ma_geometry_ext_slope_rank_short_100.png)
