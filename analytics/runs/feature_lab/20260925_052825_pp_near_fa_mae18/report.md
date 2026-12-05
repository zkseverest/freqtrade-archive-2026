# Feature Lab: pp_near_fa_mae18

**Target:** `ma_cross_quality` {'horizon': 18, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.02217 | 0.0183 |
| 2 | `ma_geometry__lower_wick` | 0.01056 | 0.0150 |
| 3 | `ma_cross_context__bars_since_high_w1` | 0.00815 | 0.0388 |
| 4 | `ma_cross_context__range_w1` | 0.00736 | 0.0046 |
| 5 | `ma_geometry__dist_max_20` | 0.00736 | 0.0276 |
| 6 | `ma_cross_context__atr_ratio_7_28` | 0.00688 | 0.0020 |
| 7 | `ma_cross_context__gap_low_w1_m1` | 0.00670 | 0.0323 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00368 | 0.0054 |
| 9 | `ma_geometry_ext__px_above_long_frac_50` | 0.00309 | 0.0088 |
| 10 | `ma_cross_context__dist_high_w1` | 0.00305 | 0.0118 |
| 11 | `ma_geometry__close_pos_in_bar` | 0.00298 | 0.0249 |
| 12 | `ma_cross_context__range_m1_over_w1` | 0.00285 | 0.0461 |
| 13 | `ma_cross_context__dist_low_w2` | 0.00236 | 0.0101 |
| 14 | `ma_cross_context__adx_slope_5` | 0.00188 | 0.0022 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 7.33 ⚠️ |
| `ma_cross_context__range_w1` | 5.87 ⚠️ |
| `ma_cross_context__dist_low_w2` | 3.67 ✅ |
| `ma_geometry_ext__px_above_long_frac_50` | 3.05 ✅ |
| `ma_cross_context__bars_since_high_w1` | 2.30 ✅ |
| `ma_geometry__dist_max_20` | 2.27 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.66 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.47 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.42 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.35 ✅ |
| `ma_geometry__lower_wick` | 1.20 ✅ |
| `ma_cross_context__adx_slope_5` | 1.13 ✅ |
| `ma_cross_context__parkinson_20` | 1.11 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02217, top_mi=0.0461, max_vif=7.33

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
