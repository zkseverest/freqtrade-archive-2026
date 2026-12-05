# Feature Lab: pp_band_ch_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__bar_range` | 0.02160 | 0.0115 |
| 2 | `ma_cross_context__dist_low_w2` | 0.00832 | 0.0029 |
| 3 | `ma_cross_context__parkinson_20` | 0.00815 | 0.0167 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.00486 | 0.0185 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00451 | 0.0297 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00371 | 0.0059 |
| 7 | `ma_geometry_ext__px_above_long_frac_50` | 0.00345 | 0.0304 |
| 8 | `ma_geometry__dist_z_50` | 0.00303 | 0.0194 |
| 9 | `ma_geometry__slope_agree` | 0.00272 | 0.0212 |
| 10 | `ma_geometry_ext__slope_rank_short_100` | 0.00256 | 0.0110 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00255 | 0.0096 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00165 | 0.0103 |
| 13 | `ma_geometry__upper_wick` | 0.00131 | 0.0131 |
| 14 | `ma_geometry__n_cross_50` | 0.00120 | 0.0184 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 8.52 ⚠️ |
| `ma_geometry_ext__px_above_long_frac_50` | 7.27 ⚠️ |
| `ma_cross_context__dist_low_w2` | 2.61 ✅ |
| `ma_cross_context__dist_low_m1` | 2.16 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.13 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.78 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.26 ✅ |
| `ma_geometry__upper_wick` | 1.25 ✅ |
| `ma_geometry__bar_range` | 1.20 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.20 ✅ |
| `ma_geometry__n_cross_50` | 1.15 ✅ |
| `ma_cross_context__parkinson_20` | 1.15 ✅ |
| `ma_geometry__slope_agree` | 1.08 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02160, top_mi=0.0304, max_vif=8.52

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)
