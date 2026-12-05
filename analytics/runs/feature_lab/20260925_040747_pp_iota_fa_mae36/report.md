# Feature Lab: pp_iota_fa_mae36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `IOTA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.03939 | 0.0154 |
| 2 | `ma_cross_context__cusum_bars_since_s` | 0.00705 | 0.0275 |
| 3 | `ma_cross_context__adx_14` | 0.00658 | 0.0122 |
| 4 | `ma_geometry__slope_long_r2_20` | 0.00611 | 0.0058 |
| 5 | `ma_geometry__close_pos_in_bar` | 0.00599 | 0.0000 |
| 6 | `ma_cross_context__adx_28` | 0.00596 | 0.0124 |
| 7 | `ma_geometry__dist_max_20` | 0.00533 | 0.0077 |
| 8 | `ma_geometry__upper_wick` | 0.00457 | 0.0000 |
| 9 | `ma_geometry__dist` | 0.00373 | 0.0149 |
| 10 | `ma_cross_context__range_m1_over_w1` | 0.00355 | 0.0259 |
| 11 | `ma_cross_context__adx_rank_200` | 0.00345 | 0.0016 |
| 12 | `ma_geometry__body_to_range` | 0.00326 | 0.0259 |
| 13 | `ma_cross_context__gap_low_w1_m1` | 0.00301 | 0.0329 |
| 14 | `ma_geometry__dist_lag5` | 0.00209 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 8.07 ⚠️ |
| `ma_cross_context__adx_rank_200` | 4.24 ✅ |
| `ma_cross_context__adx_28` | 3.60 ✅ |
| `ma_geometry__dist_lag5` | 2.24 ✅ |
| `ma_geometry__dist` | 1.87 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.68 ✅ |
| `ma_geometry__dist_max_20` | 1.50 ✅ |
| `ma_cross_context__vol_rank_200` | 1.42 ✅ |
| `ma_geometry__upper_wick` | 1.40 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.31 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.30 ✅ |
| `ma_geometry__body_to_range` | 1.29 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.27 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03939, top_mi=0.0329, max_vif=8.07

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

![joint_ma_cross_context_cusum_bars_since_s](plots/joint_ma_cross_context_cusum_bars_since_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
