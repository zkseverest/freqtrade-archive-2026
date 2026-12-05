# Feature Lab: t3_atom_r72

**Target:** `ma_cross_outcome` {'horizon': 72, 'sl_mult': 2.5, 'tp_mult': 3.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `ATOM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__bars_since_px_cross_long` | 0.01184 | 0.0123 |
| 2 | `ma_cross_context__cusum_rate_96` | 0.01137 | 0.0665 |
| 3 | `ma_cross_context__cusum_fill_pos_s` | 0.00788 | 0.0386 |
| 4 | `ma_cross_context__atr_change_10` | 0.00639 | 0.0204 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00614 | 0.0292 |
| 6 | `ma_cross_context__range_m1_over_w1` | 0.00584 | 0.0685 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.00541 | 0.0019 |
| 8 | `ma_geometry__slope_long_20` | 0.00442 | 0.0027 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00374 | 0.0229 |
| 10 | `ma_geometry__dist_lag5` | 0.00290 | 0.0193 |
| 11 | `ma_cross_context__dist_high_w2` | 0.00252 | 0.0223 |
| 12 | `ma_cross_context__adx_28` | 0.00173 | 0.0396 |
| 13 | `ma_cross_context__gap_low_w1_m1` | 0.00127 | 0.0130 |
| 14 | `ma_geometry__efficiency_20` | 0.00123 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 3.62 ✅ |
| `ma_geometry__dist_lag5` | 2.88 ✅ |
| `ma_cross_context__dist_high_w2` | 2.41 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.16 ✅ |
| `ma_cross_context__atr_change_10` | 2.04 ✅ |
| `ma_cross_context__adx_slope_5` | 1.75 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.69 ✅ |
| `ma_cross_context__adx_28` | 1.64 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.47 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.31 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.27 ✅ |
| `ma_geometry__efficiency_20` | 1.09 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.09 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01184, top_mi=0.0685, max_vif=3.62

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

![joint_ma_cross_context_cusum_fill_pos_s](plots/joint_ma_cross_context_cusum_fill_pos_s.png)

![joint_ma_cross_context_cusum_rate_96](plots/joint_ma_cross_context_cusum_rate_96.png)

![joint_ma_geometry_ext_bars_since_px_cross_long](plots/joint_ma_geometry_ext_bars_since_px_cross_long.png)
