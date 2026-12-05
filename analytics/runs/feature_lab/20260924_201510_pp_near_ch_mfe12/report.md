# Feature Lab: pp_near_ch_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__di_plus` | 0.02077 | 0.0460 |
| 2 | `ma_cross_context__adx_change_1` | 0.01562 | 0.0276 |
| 3 | `ma_geometry__slope_long_r2_20` | 0.01479 | 0.0000 |
| 4 | `ma_geometry__body_to_range` | 0.01287 | 0.0000 |
| 5 | `ma_cross_context__cusum_fill_pos_s` | 0.00983 | 0.0207 |
| 6 | `ma_cross_context__bb_width_rank_200` | 0.00965 | 0.0280 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00884 | 0.0580 |
| 8 | `ma_geometry__bar_range` | 0.00783 | 0.0192 |
| 9 | `ma_geometry__dist_pct` | 0.00757 | 0.0403 |
| 10 | `ma_cross_context__adx_28` | 0.00711 | 0.0074 |
| 11 | `ma_geometry__dist_max_20` | 0.00597 | 0.0281 |
| 12 | `ma_cross_context__adx_slope_5` | 0.00556 | 0.0210 |
| 13 | `ma_cross_context__bb_width_20` | 0.00470 | 0.0435 |
| 14 | `ma_geometry__lower_wick` | 0.00455 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__bar_range` | 2.79 ✅ |
| `ma_cross_context__di_plus` | 2.48 ✅ |
| `ma_geometry__lower_wick` | 2.45 ✅ |
| `ma_cross_context__adx_slope_5` | 2.38 ✅ |
| `ma_cross_context__adx_change_1` | 2.32 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.23 ✅ |
| `ma_geometry__dist_pct` | 2.13 ✅ |
| `ma_cross_context__bb_width_20` | 2.04 ✅ |
| `ma_geometry__body_to_range` | 1.72 ✅ |
| `ma_cross_context__adx_28` | 1.68 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.43 ✅ |
| `ma_geometry__dist_max_20` | 1.36 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.14 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02077, top_mi=0.0580, max_vif=2.79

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)
