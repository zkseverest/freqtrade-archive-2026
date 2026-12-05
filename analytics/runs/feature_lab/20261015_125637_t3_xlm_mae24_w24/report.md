# Feature Lab: t3_xlm_mae24_w24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `XLM/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_net_f` | 0.02072 | 0.0102 |
| 2 | `ma_cross_context__range_m1_over_w1` | 0.01359 | 0.0553 |
| 3 | `ma_geometry__lower_wick` | 0.01073 | 0.0000 |
| 4 | `ma_cross_context__adx_rank_200` | 0.01055 | 0.0468 |
| 5 | `ma_geometry__body_to_range` | 0.00968 | 0.0000 |
| 6 | `ma_geometry__dist` | 0.00965 | 0.0000 |
| 7 | `ma_geometry_ext__ribbon_width` | 0.00957 | 0.0437 |
| 8 | `ma_cross_context__atr_ratio_7_28` | 0.00863 | 0.0777 |
| 9 | `ma_geometry__efficiency_20` | 0.00690 | 0.0046 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00583 | 0.0000 |
| 11 | `ma_cross_context__parkinson_20` | 0.00533 | 0.0157 |
| 12 | `ma_geometry__dist_acc` | 0.00530 | 0.0000 |
| 13 | `ma_cross_context__gap_high_w1_m1` | 0.00506 | 0.0058 |
| 14 | `ma_geometry_ext__slope_rank_short_100` | 0.00472 | 0.0112 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist` | 2.97 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.86 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.02 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.92 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.89 ✅ |
| `ma_geometry__lower_wick` | 1.66 ✅ |
| `ma_geometry__dist_acc` | 1.59 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.48 ✅ |
| `ma_cross_context__cusum_net_f` | 1.45 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.35 ✅ |
| `ma_geometry__body_to_range` | 1.30 ✅ |
| `ma_cross_context__adx_rank_200` | 1.25 ✅ |
| `ma_geometry__efficiency_20` | 1.20 ✅ |
| `ma_cross_context__parkinson_20` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02072, top_mi=0.0777, max_vif=2.97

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

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)

![joint_ma_cross_context_range_m1_over_w1](plots/joint_ma_cross_context_range_m1_over_w1.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
