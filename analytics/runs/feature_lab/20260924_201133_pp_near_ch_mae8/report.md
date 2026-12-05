# Feature Lab: pp_near_ch_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_cross_context__gap_low_w1_m1` | 0.01313 | 0.0365 |
| 2 | `ma_cross_context__dist_low_w2` | 0.01245 | 0.0930 |
| 3 | `ma_geometry__close_pos_in_bar` | 0.00729 | 0.0619 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.00719 | 0.0030 |
| 5 | `ma_geometry__dist_lag5` | 0.00689 | 0.0077 |
| 6 | `ma_cross_context__adx_fast_slow` | 0.00682 | 0.0552 |
| 7 | `ma_cross_context__atr_ratio_7_28` | 0.00656 | 0.0355 |
| 8 | `ma_geometry_ext__bars_to_cross_est` | 0.00656 | 0.0012 |
| 9 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00602 | 0.0675 |
| 10 | `ma_cross_context__adx_14` | 0.00575 | 0.0559 |
| 11 | `ma_geometry__dist_pct_rank_200` | 0.00523 | 0.0101 |
| 12 | `ma_geometry_ext__ribbon_width` | 0.00464 | 0.0000 |
| 13 | `ma_cross_context__bb_width_rank_200` | 0.00432 | 0.0238 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__rvol_ratio_10_50` | 2.40 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.07 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.07 ✅ |
| `ma_cross_context__adx_14` | 1.94 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.69 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.67 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.66 ✅ |
| `ma_cross_context__dist_low_w2` | 1.63 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.39 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.35 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.22 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.21 ✅ |
| `ma_geometry__dist_lag5` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01313, top_mi=0.0930, max_vif=2.40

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_geometry_close_pos_in_bar](plots/joint_ma_geometry_close_pos_in_bar.png)
