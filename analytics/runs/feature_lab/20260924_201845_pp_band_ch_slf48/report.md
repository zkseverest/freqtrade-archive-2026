# Feature Lab: pp_band_ch_slf48

**Target:** `ma_cross_stop_survival` {'horizon': 48, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 5, 'long': 20, 'kind': 'sma'}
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
| 1 | `ma_geometry_ext__bars_to_cross_est` | 0.01804 | 0.0267 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.01390 | 0.0215 |
| 3 | `ma_geometry__bar_range` | 0.01362 | 0.0038 |
| 4 | `ma_cross_context__vol_rank_200` | 0.01042 | 0.0169 |
| 5 | `ma_cross_context__dist_low_w2` | 0.00760 | 0.0070 |
| 6 | `ma_cross_context__bars_since_low_w1` | 0.00512 | 0.0381 |
| 7 | `ma_cross_context__adx_change_1` | 0.00503 | 0.0007 |
| 8 | `ma_geometry__dist_max_20` | 0.00495 | 0.0000 |
| 9 | `ma_geometry__body_to_range` | 0.00422 | 0.0000 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00412 | 0.0099 |
| 11 | `ma_cross_context__adx_28` | 0.00405 | 0.0145 |
| 12 | `ma_cross_context__dist_low_m1` | 0.00404 | 0.0117 |
| 13 | `ma_cross_context__cusum_bars_since_s` | 0.00333 | 0.0088 |
| 14 | `ma_geometry__prev_state_len` | 0.00311 | 0.0060 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_low_w2` | 2.43 ✅ |
| `ma_cross_context__dist_low_m1` | 2.24 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.55 ✅ |
| `ma_geometry__dist_max_20` | 1.54 ✅ |
| `ma_cross_context__adx_change_1` | 1.50 ✅ |
| `ma_geometry__bar_range` | 1.39 ✅ |
| `ma_cross_context__adx_28` | 1.36 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.32 ✅ |
| `ma_cross_context__vol_rank_200` | 1.29 ✅ |
| `ma_geometry__prev_state_len` | 1.22 ✅ |
| `ma_geometry__body_to_range` | 1.15 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.06 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.06 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01804, top_mi=0.0381, max_vif=2.43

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

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_ext_bars_to_cross_est](plots/joint_ma_geometry_ext_bars_to_cross_est.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
