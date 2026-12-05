# Feature Lab: pp_bch_ch_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_w2` | 0.01109 | 0.0007 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.00838 | 0.0036 |
| 3 | `ma_geometry__dist_lag1` | 0.00725 | 0.0093 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.00642 | 0.0023 |
| 5 | `ma_cross_context__cusum_fill_neg_s` | 0.00597 | 0.0003 |
| 6 | `ma_geometry__dist_lag3` | 0.00579 | 0.0073 |
| 7 | `ma_geometry__slope_long_10` | 0.00463 | 0.0057 |
| 8 | `ma_cross_context__bars_since_low_w1` | 0.00381 | 0.0067 |
| 9 | `ma_geometry__dist_min_20` | 0.00369 | 0.0033 |
| 10 | `ma_geometry__bar_range` | 0.00358 | 0.0041 |
| 11 | `ma_cross_context__bb_width_20` | 0.00338 | 0.0234 |
| 12 | `ma_cross_context__cusum_net_s` | 0.00336 | 0.0034 |
| 13 | `ma_geometry__dist_max_20` | 0.00292 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_10` | 5.63 ⚠️ |
| `ma_geometry__dist_lag3` | 5.51 ⚠️ |
| `ma_cross_context__cusum_net_s` | 4.87 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 4.45 ✅ |
| `ma_geometry__dist_lag1` | 2.91 ✅ |
| `ma_geometry__dist_max_20` | 2.19 ✅ |
| `ma_geometry__dist_min_20` | 2.16 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.70 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.52 ✅ |
| `ma_cross_context__dist_low_w2` | 1.51 ✅ |
| `ma_cross_context__bb_width_20` | 1.32 ✅ |
| `ma_geometry__bar_range` | 1.24 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01109, top_mi=0.0234, max_vif=5.63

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)
