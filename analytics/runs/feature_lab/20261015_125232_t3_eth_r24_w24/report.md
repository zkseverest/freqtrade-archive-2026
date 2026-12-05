# Feature Lab: t3_eth_r24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 12, 'long': 48, 'kind': 'wma'}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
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
| 1 | `ma_geometry__dist_std_20` | 0.01907 | 0.0306 |
| 2 | `ma_cross_context__bb_width_20` | 0.01292 | 0.2465 |
| 3 | `ma_cross_context__gap_high_w1_m1` | 0.01208 | 0.1066 |
| 4 | `ma_cross_context__range_m1_over_w1` | 0.01014 | 0.0863 |
| 5 | `ma_cross_context__natr_14` | 0.00969 | 0.3111 |
| 6 | `ma_geometry__bar_range` | 0.00878 | 0.0496 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00782 | 0.0137 |
| 8 | `ma_cross_context__dist_high_w1` | 0.00739 | 0.0117 |
| 9 | `ma_geometry__slope_long_5` | 0.00713 | 0.0093 |
| 10 | `ma_cross_context__bb_width_rank_200` | 0.00643 | 0.0987 |
| 11 | `ma_geometry__slope_long_r2_20` | 0.00590 | 0.0794 |
| 12 | `ma_cross_context__adx_fast_slow` | 0.00520 | 0.0325 |
| 13 | `ma_geometry_ext__ribbon_width` | 0.00405 | 0.0181 |
| 14 | `ma_cross_context__dist_high_w2` | 0.00308 | 0.0273 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 9.08 ⚠️ |
| `ma_cross_context__natr_14` | 6.59 ⚠️ |
| `ma_cross_context__dist_high_w2` | 3.11 ✅ |
| `ma_geometry__dist_std_20` | 2.77 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.74 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.36 ✅ |
| `ma_cross_context__dist_high_w1` | 2.22 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.10 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.05 ✅ |
| `ma_geometry__slope_long_5` | 2.03 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.58 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.21 ✅ |
| `ma_geometry__bar_range` | 1.07 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01907, top_mi=0.3111, max_vif=9.08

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_geometry_dist_std_20](plots/joint_ma_geometry_dist_std_20.png)
