# Feature Lab: t3_link_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 3.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__rvol_ratio_10_50` | 0.03260 | 0.0126 |
| 2 | `ma_cross_context__cusum_bars_since_s` | 0.01520 | 0.0040 |
| 3 | `ma_geometry__bar_range` | 0.00892 | 0.0000 |
| 4 | `ma_geometry__upper_wick` | 0.00705 | 0.0237 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00633 | 0.0241 |
| 6 | `ma_cross_context__adx_28` | 0.00559 | 0.0118 |
| 7 | `ma_geometry__efficiency_20` | 0.00532 | 0.0103 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00487 | 0.0218 |
| 9 | `ma_cross_context__atr_change_10` | 0.00422 | 0.0051 |
| 10 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00394 | 0.0144 |
| 11 | `ma_geometry__slope_short_streak` | 0.00329 | 0.0050 |
| 12 | `ma_cross_context__adx_slope_5` | 0.00315 | 0.0073 |
| 13 | `ma_geometry__dist_lag5` | 0.00312 | 0.0000 |
| 14 | `ma_cross_context__bb_width_rank_200` | 0.00205 | 0.0067 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 3.13 ✅ |
| `ma_geometry__slope_short_streak` | 2.93 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.80 ✅ |
| `ma_cross_context__vol_rank_200` | 2.61 ✅ |
| `ma_cross_context__atr_change_10` | 2.21 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.15 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.86 ✅ |
| `ma_cross_context__adx_28` | 1.56 ✅ |
| `ma_cross_context__adx_slope_5` | 1.54 ✅ |
| `ma_geometry__bar_range` | 1.37 ✅ |
| `ma_geometry__efficiency_20` | 1.36 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.23 ✅ |
| `ma_cross_context__pos_in_m1` | 1.12 ✅ |
| `ma_geometry__upper_wick` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03260, top_mi=0.0241, max_vif=3.13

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
