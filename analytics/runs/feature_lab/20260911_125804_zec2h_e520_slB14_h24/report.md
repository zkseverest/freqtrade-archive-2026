# Feature Lab: zec2h_e520_slB14_h24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'mode': 'sl_first', 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__range_w1` | 0.02970 | 0.0183 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01564 | 0.0063 |
| 3 | `ma_geometry_ext__bars_to_cross_est` | 0.01364 | 0.0096 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.01307 | 0.0291 |
| 5 | `ma_geometry__approach_gap` | 0.01007 | 0.0071 |
| 6 | `ma_geometry__px_vs_long_pct` | 0.00681 | 0.0172 |
| 7 | `ma_cross_context__atr_change_10` | 0.00677 | 0.0117 |
| 8 | `ma_cross_context__cusum_fill_neg_s` | 0.00593 | 0.0194 |
| 9 | `ma_geometry_ext__atr_vs_dist` | 0.00405 | 0.0071 |
| 10 | `ma_cross_context__parkinson_20` | 0.00395 | 0.0025 |
| 11 | `ma_geometry_ext__px_above_short_frac_20` | 0.00349 | 0.0288 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00309 | 0.0218 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00261 | 0.0307 |
| 14 | `ma_geometry__dist_std_20` | 0.00205 | 0.0012 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__bars_to_cross_est` | 3.63 ✅ |
| `ma_cross_context__atr_change_10` | 3.07 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.85 ✅ |
| `ma_geometry__approach_gap` | 2.50 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.37 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 2.24 ✅ |
| `ma_geometry__dist_std_20` | 2.05 ✅ |
| `ma_cross_context__range_w1` | 1.89 ✅ |
| `ma_cross_context__vol_x_adx` | 1.87 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.80 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.79 ✅ |
| `ma_geometry__px_vs_long_pct` | 1.62 ✅ |
| `ma_cross_context__parkinson_20` | 1.21 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02970, top_mi=0.0307, max_vif=3.63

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

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)
