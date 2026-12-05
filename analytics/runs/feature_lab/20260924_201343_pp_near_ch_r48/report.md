# Feature Lab: pp_near_ch_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_cross_context__dist_low_w2` | 0.02027 | 0.0954 |
| 2 | `ma_cross_context__adx_28` | 0.01730 | 0.0139 |
| 3 | `ma_geometry_ext__slope_rank_short_100` | 0.01468 | 0.0582 |
| 4 | `ma_geometry__dist_max_20` | 0.01108 | 0.0205 |
| 5 | `ma_cross_context__adx_slope_5` | 0.00730 | 0.0080 |
| 6 | `ma_geometry_ext__slope_short_std_20` | 0.00713 | 0.0361 |
| 7 | `ma_geometry__bar_range` | 0.00696 | 0.0073 |
| 8 | `ma_cross_context__cusum_fill_pos_f` | 0.00591 | 0.0198 |
| 9 | `ma_geometry__body_to_range` | 0.00523 | 0.0075 |
| 10 | `ma_cross_context__adx_14` | 0.00486 | 0.0276 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00394 | 0.0440 |
| 12 | `ma_cross_context__vol_x_adx` | 0.00352 | 0.1361 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00317 | 0.0086 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00299 | 0.0676 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 3.70 ✅ |
| `ma_cross_context__vol_x_adx` | 3.06 ✅ |
| `ma_cross_context__adx_28` | 2.79 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.74 ✅ |
| `ma_geometry__dist_max_20` | 2.52 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.24 ✅ |
| `ma_cross_context__adx_slope_5` | 1.83 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.80 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.66 ✅ |
| `ma_cross_context__dist_low_w2` | 1.59 ✅ |
| `ma_geometry__bar_range` | 1.56 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.55 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.19 ✅ |
| `ma_geometry__body_to_range` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02027, top_mi=0.1361, max_vif=3.70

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

![joint_ma_cross_context_adx_28](plots/joint_ma_cross_context_adx_28.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_ext_slope_rank_short_100](plots/joint_ma_geometry_ext_slope_rank_short_100.png)
