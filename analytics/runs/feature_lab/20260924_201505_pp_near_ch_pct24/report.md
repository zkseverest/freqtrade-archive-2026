# Feature Lab: pp_near_ch_pct24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'pct', 'short': 8, 'long': 34, 'kind': 'ema'}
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
| 1 | `ma_geometry__prev_state_len` | 0.03928 | 0.0527 |
| 2 | `ma_cross_context__atr_ratio_7_28` | 0.02031 | 0.0426 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.01462 | 0.0864 |
| 4 | `ma_cross_context__adx_slope_5` | 0.01342 | 0.0224 |
| 5 | `ma_cross_context__range_m1_over_w1` | 0.01122 | 0.0265 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00995 | 0.0086 |
| 7 | `ma_geometry__dist_max_20` | 0.00942 | 0.0335 |
| 8 | `ma_geometry_ext__curv_long_10` | 0.00933 | 0.0478 |
| 9 | `ma_cross_context__adx_28` | 0.00843 | 0.0098 |
| 10 | `ma_geometry__bar_range` | 0.00553 | 0.0158 |
| 11 | `ma_cross_context__adx_14` | 0.00498 | 0.0124 |
| 12 | `ma_cross_context__bb_width_20` | 0.00471 | 0.3072 |
| 13 | `ma_cross_context__dist_high_w1` | 0.00468 | 0.0221 |
| 14 | `ma_cross_context__dist_low_w1` | 0.00423 | 0.0251 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_max_20` | 4.38 ✅ |
| `ma_geometry_ext__curv_long_10` | 4.33 ✅ |
| `ma_cross_context__adx_14` | 2.83 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.76 ✅ |
| `ma_cross_context__adx_28` | 2.45 ✅ |
| `ma_cross_context__bb_width_20` | 1.99 ✅ |
| `ma_cross_context__adx_slope_5` | 1.83 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.72 ✅ |
| `ma_geometry__prev_state_len` | 1.70 ✅ |
| `ma_cross_context__dist_high_w1` | 1.66 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.54 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.50 ✅ |
| `ma_cross_context__dist_low_w1` | 1.49 ✅ |
| `ma_geometry__bar_range` | 1.39 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03928, top_mi=0.3072, max_vif=4.38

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_prev_state_len](plots/joint_ma_geometry_prev_state_len.png)
