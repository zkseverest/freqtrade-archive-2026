# Feature Lab: pp_near_ch_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_cross_context__dist_low_w2` | 0.02492 | 0.0833 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.01026 | 0.0530 |
| 3 | `ma_geometry__dist_pct` | 0.01013 | 0.0529 |
| 4 | `ma_cross_context__adx_28` | 0.00963 | 0.0022 |
| 5 | `ma_geometry_ext__slope_short_std_20` | 0.00790 | 0.0425 |
| 6 | `ma_cross_context__cusum_fill_pos_s` | 0.00674 | 0.0312 |
| 7 | `ma_geometry__body_to_range` | 0.00663 | 0.0264 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00606 | 0.1198 |
| 9 | `ma_geometry__efficiency_20` | 0.00509 | 0.0063 |
| 10 | `ma_geometry_ext__mid_vs_long` | 0.00335 | 0.0222 |
| 11 | `ma_cross_context__dist_high_w1` | 0.00205 | 0.0167 |
| 12 | `ma_geometry__dist_std_20` | 0.00196 | 0.0000 |
| 13 | `ma_cross_context__rvol_ratio_10_50` | 0.00187 | 0.0468 |
| 14 | `ma_geometry__n_cross_100` | 0.00171 | 0.0111 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 2.79 ✅ |
| `ma_geometry__dist_std_20` | 2.27 ✅ |
| `ma_cross_context__vol_x_adx` | 2.22 ✅ |
| `ma_cross_context__dist_high_w1` | 2.12 ✅ |
| `ma_geometry__dist_pct` | 2.02 ✅ |
| `ma_cross_context__adx_28` | 2.02 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.81 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.81 ✅ |
| `ma_cross_context__dist_low_w2` | 1.67 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.55 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.52 ✅ |
| `ma_geometry__n_cross_100` | 1.31 ✅ |
| `ma_geometry__efficiency_20` | 1.20 ✅ |
| `ma_geometry__body_to_range` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02492, top_mi=0.1198, max_vif=2.79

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

![joint_ma_geometry_dist_pct](plots/joint_ma_geometry_dist_pct.png)
