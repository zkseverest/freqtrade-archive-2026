# Feature Lab: pp_dot_fa_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bars_since_low_w1` | 0.01214 | 0.0373 |
| 2 | `ma_cross_context__rvol_ratio_10_50` | 0.01036 | 0.0585 |
| 3 | `ma_cross_context__dist_high_w2` | 0.00943 | 0.0060 |
| 4 | `ma_geometry__bar_range` | 0.00774 | 0.0406 |
| 5 | `ma_cross_context__cusum_fill_neg_s` | 0.00616 | 0.0402 |
| 6 | `ma_geometry__upper_wick` | 0.00576 | 0.0090 |
| 7 | `ma_cross_context__dist_high_w1` | 0.00555 | 0.0107 |
| 8 | `ma_geometry__lower_wick` | 0.00403 | 0.0110 |
| 9 | `ma_cross_context__range_w1` | 0.00330 | 0.0117 |
| 10 | `ma_cross_context__adx_28` | 0.00316 | 0.0131 |
| 11 | `ma_cross_context__cusum_net_s` | 0.00302 | 0.0457 |
| 12 | `ma_geometry__dist_min_20` | 0.00259 | 0.0336 |
| 13 | `ma_geometry__close_pos_in_bar` | 0.00237 | 0.0277 |
| 14 | `ma_cross_context__di_plus` | 0.00219 | 0.0079 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 6.10 ⚠️ |
| `ma_cross_context__cusum_net_s` | 5.49 ⚠️ |
| `ma_cross_context__cusum_fill_neg_s` | 4.71 ✅ |
| `ma_cross_context__range_w1` | 3.63 ✅ |
| `ma_cross_context__dist_high_w2` | 2.32 ✅ |
| `ma_geometry__dist_min_20` | 2.24 ✅ |
| `ma_cross_context__di_plus` | 2.14 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.96 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.85 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.65 ✅ |
| `ma_geometry__bar_range` | 1.58 ✅ |
| `ma_geometry__lower_wick` | 1.58 ✅ |
| `ma_cross_context__adx_28` | 1.50 ✅ |
| `ma_geometry__upper_wick` | 1.31 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01214, top_mi=0.0585, max_vif=6.10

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

![joint_ma_cross_context_bars_since_low_w1](plots/joint_ma_cross_context_bars_since_low_w1.png)

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
