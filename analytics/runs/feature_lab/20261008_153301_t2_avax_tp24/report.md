# Feature Lab: t2_avax_tp24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_std_20` | 0.02060 | 0.0046 |
| 2 | `ma_geometry__bar_range` | 0.01780 | 0.0060 |
| 3 | `ma_cross_context__di_plus` | 0.01771 | 0.0177 |
| 4 | `ma_geometry__efficiency_20` | 0.01559 | 0.0000 |
| 5 | `ma_geometry__dist_lag5` | 0.01106 | 0.0047 |
| 6 | `ma_cross_context__adx_change_1` | 0.00912 | 0.0132 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00872 | 0.0107 |
| 8 | `ma_cross_context__adx_28` | 0.00854 | 0.0091 |
| 9 | `ma_cross_context__dist_low_w1` | 0.00841 | 0.0026 |
| 10 | `ma_cross_context__atr_ratio_7_28` | 0.00806 | 0.0101 |
| 11 | `ma_geometry__dist_min_20` | 0.00793 | 0.0000 |
| 12 | `ma_cross_context__adx_14` | 0.00780 | 0.0056 |
| 13 | `ma_cross_context__adx_rank_200` | 0.00593 | 0.0235 |
| 14 | `ma_geometry__close_pos_in_bar` | 0.00571 | 0.0349 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 4.76 ✅ |
| `ma_geometry__dist_lag5` | 4.00 ✅ |
| `ma_geometry__dist_min_20` | 3.36 ✅ |
| `ma_cross_context__adx_rank_200` | 3.05 ✅ |
| `ma_cross_context__di_plus` | 2.97 ✅ |
| `ma_geometry__dist_std_20` | 2.85 ✅ |
| `ma_cross_context__dist_low_w1` | 2.42 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.08 ✅ |
| `ma_cross_context__adx_28` | 1.96 ✅ |
| `ma_geometry__efficiency_20` | 1.63 ✅ |
| `ma_cross_context__adx_change_1` | 1.62 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.60 ✅ |
| `ma_geometry__bar_range` | 1.46 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02060, top_mi=0.0349, max_vif=4.76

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

![joint_ma_cross_context_di_plus](plots/joint_ma_cross_context_di_plus.png)

![joint_ma_geometry_bar_range](plots/joint_ma_geometry_bar_range.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
