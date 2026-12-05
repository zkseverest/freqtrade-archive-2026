# Feature Lab: t2_ada_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__dist_low_m1` | 0.02014 | 0.0104 |
| 2 | `ma_cross_context__bars_since_high_w1` | 0.01771 | 0.0344 |
| 3 | `ma_cross_context__adx_change_1` | 0.01746 | 0.0255 |
| 4 | `ma_cross_context__adx_rank_200` | 0.01569 | 0.0473 |
| 5 | `ma_geometry_ext__px_above_short_frac_20` | 0.01341 | 0.0146 |
| 6 | `ma_geometry__lower_wick` | 0.01292 | 0.0000 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.01020 | 0.0052 |
| 8 | `ma_geometry__body` | 0.00991 | 0.0000 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00795 | 0.0000 |
| 10 | `ma_geometry__upper_wick` | 0.00665 | 0.0042 |
| 11 | `ma_geometry__bar_range` | 0.00529 | 0.0043 |
| 12 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00522 | 0.0526 |
| 13 | `ma_cross_context__pos_in_w2` | 0.00407 | 0.0131 |
| 14 | `ma_cross_context__cusum_bars_since_s` | 0.00382 | 0.0008 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__bar_range` | 2.01 ✅ |
| `ma_cross_context__pos_in_w2` | 2.01 ✅ |
| `ma_geometry__body` | 1.79 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.76 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.71 ✅ |
| `ma_cross_context__adx_change_1` | 1.51 ✅ |
| `ma_geometry__lower_wick` | 1.49 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.44 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.39 ✅ |
| `ma_cross_context__adx_rank_200` | 1.37 ✅ |
| `ma_cross_context__dist_low_m1` | 1.30 ✅ |
| `ma_geometry__upper_wick` | 1.26 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.20 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02014, top_mi=0.0526, max_vif=2.01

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)
