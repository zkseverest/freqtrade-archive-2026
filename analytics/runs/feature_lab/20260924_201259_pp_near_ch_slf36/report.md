# Feature Lab: pp_near_ch_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.0, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__close_pos_in_bar` | 0.03556 | 0.0062 |
| 2 | `ma_cross_context__dist_low_w2` | 0.01416 | 0.0480 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.01118 | 0.0476 |
| 4 | `ma_cross_context__bars_since_high_w1` | 0.00705 | 0.0148 |
| 5 | `ma_geometry__dist_max_20` | 0.00688 | 0.0000 |
| 6 | `ma_cross_context__range_w1` | 0.00613 | 0.0586 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00613 | 0.0005 |
| 8 | `ma_cross_context__dist_high_w2` | 0.00419 | 0.0017 |
| 9 | `ma_geometry_ext__slope_rank_short_100` | 0.00368 | 0.0074 |
| 10 | `ma_cross_context__atr_ratio_7_28` | 0.00328 | 0.0054 |
| 11 | `ma_cross_context__pos_in_w1` | 0.00313 | 0.0269 |
| 12 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00193 | 0.0015 |
| 13 | `ma_geometry__dist_min_20` | 0.00190 | 0.0225 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 5.00 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 4.09 ✅ |
| `ma_geometry__dist_max_20` | 3.94 ✅ |
| `ma_cross_context__pos_in_w1` | 2.82 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.43 ✅ |
| `ma_cross_context__dist_high_w2` | 2.42 ✅ |
| `ma_cross_context__range_w1` | 2.26 ✅ |
| `ma_cross_context__bars_since_high_w1` | 2.07 ✅ |
| `ma_cross_context__dist_low_w2` | 1.91 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.57 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.50 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.35 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.03556, top_mi=0.0586, max_vif=5.00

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
