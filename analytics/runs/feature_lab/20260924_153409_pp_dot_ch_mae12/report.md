# Feature Lab: pp_dot_ch_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__adx_slope_5` | 0.02235 | 0.0081 |
| 2 | `ma_cross_context__adx_28` | 0.01657 | 0.0076 |
| 3 | `ma_cross_context__cusum_net_s` | 0.01334 | 0.0080 |
| 4 | `ma_cross_context__adx_change_1` | 0.00828 | 0.0362 |
| 5 | `ma_cross_context__cusum_fill_neg_f` | 0.00796 | 0.0104 |
| 6 | `ma_geometry__body` | 0.00705 | 0.0000 |
| 7 | `ma_geometry__dist` | 0.00672 | 0.0000 |
| 8 | `ma_geometry_ext__atr_vs_dist` | 0.00583 | 0.0257 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00528 | 0.0571 |
| 10 | `ma_cross_context__vol_rank_200` | 0.00522 | 0.0136 |
| 11 | `ma_geometry__approach_gap` | 0.00496 | 0.0000 |
| 12 | `ma_cross_context__dist_low_w1` | 0.00463 | 0.0546 |
| 13 | `ma_geometry__dist_std_20` | 0.00401 | 0.0000 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00370 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_change_1` | 3.13 ✅ |
| `ma_cross_context__adx_slope_5` | 3.03 ✅ |
| `ma_cross_context__dist_low_w1` | 2.62 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.33 ✅ |
| `ma_geometry__dist` | 2.17 ✅ |
| `ma_cross_context__adx_28` | 2.10 ✅ |
| `ma_geometry__dist_std_20` | 2.03 ✅ |
| `ma_cross_context__cusum_net_s` | 1.69 ✅ |
| `ma_cross_context__vol_rank_200` | 1.54 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.48 ✅ |
| `ma_geometry__body` | 1.41 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.29 ✅ |
| `ma_geometry__approach_gap` | 1.28 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.27 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02235, top_mi=0.0571, max_vif=3.13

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_cusum_net_s](plots/joint_ma_cross_context_cusum_net_s.png)
