# Feature Lab: pp_bch_ch_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01115 | 0.0045 |
| 2 | `ma_geometry__bar_range` | 0.01111 | 0.0015 |
| 3 | `ma_cross_context__vol_x_adx` | 0.00940 | 0.0159 |
| 4 | `ma_cross_context__range_w1` | 0.00615 | 0.0068 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00560 | 0.0041 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00482 | 0.0021 |
| 7 | `ma_cross_context__dist_high_m1` | 0.00410 | 0.0304 |
| 8 | `ma_cross_context__cusum_net_s` | 0.00312 | 0.0101 |
| 9 | `ma_cross_context__rvol_ratio_10_50` | 0.00303 | 0.0153 |
| 10 | `ma_geometry__dist_lag3` | 0.00261 | 0.0075 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00258 | 0.0207 |
| 12 | `ma_cross_context__vol_rank_200` | 0.00179 | 0.0458 |
| 13 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00152 | 0.0171 |
| 14 | `ma_cross_context__adx_28` | 0.00109 | 0.0152 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 3.45 ✅ |
| `ma_cross_context__vol_x_adx` | 3.42 ✅ |
| `ma_cross_context__adx_28` | 2.21 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.19 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.91 ✅ |
| `ma_cross_context__parkinson_20` | 1.68 ✅ |
| `ma_cross_context__range_w1` | 1.65 ✅ |
| `ma_cross_context__cusum_net_s` | 1.40 ✅ |
| `ma_geometry__dist_lag3` | 1.40 ✅ |
| `ma_cross_context__dist_high_m1` | 1.30 ✅ |
| `ma_geometry__bar_range` | 1.28 ✅ |
| `ma_cross_context__adx_slope_5` | 1.21 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.15 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01115, top_mi=0.0458, max_vif=3.45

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
