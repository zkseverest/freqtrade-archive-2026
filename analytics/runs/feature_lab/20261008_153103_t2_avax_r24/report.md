# Feature Lab: t2_avax_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 40, 'kind': 'ema'}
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
| 1 | `ma_geometry__dist_pct_rank_200` | 0.01566 | 0.0115 |
| 2 | `ma_geometry_ext__slope_short_std_20` | 0.00820 | 0.0108 |
| 3 | `ma_cross_context__di_minus` | 0.00717 | 0.0032 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00716 | 0.0340 |
| 5 | `ma_geometry__close_pos_in_bar` | 0.00695 | 0.0265 |
| 6 | `ma_cross_context__adx_change_1` | 0.00622 | 0.0126 |
| 7 | `ma_cross_context__atr_ratio_7_28` | 0.00487 | 0.0035 |
| 8 | `ma_cross_context__vol_rank_200` | 0.00474 | 0.0781 |
| 9 | `ma_cross_context__pos_in_m1` | 0.00441 | 0.0197 |
| 10 | `ma_cross_context__cusum_rate_96` | 0.00435 | 0.1084 |
| 11 | `ma_geometry_ext__dist_curv_10` | 0.00353 | 0.0313 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00337 | 0.0858 |
| 13 | `ma_cross_context__parkinson_20` | 0.00254 | 0.2092 |
| 14 | `ma_geometry_ext__bars_to_cross_est` | 0.00238 | 0.0485 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_rank_200` | 4.86 ✅ |
| `ma_cross_context__vol_rank_200` | 4.28 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.84 ✅ |
| `ma_cross_context__vol_x_adx` | 2.57 ✅ |
| `ma_cross_context__di_minus` | 2.42 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 2.38 ✅ |
| `ma_geometry__dist_pct_rank_200` | 2.07 ✅ |
| `ma_cross_context__parkinson_20` | 1.58 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.55 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.53 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.39 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.33 ✅ |
| `ma_cross_context__pos_in_m1` | 1.31 ✅ |
| `ma_cross_context__adx_change_1` | 1.30 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01566, top_mi=0.2092, max_vif=4.86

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

![joint_ma_cross_context_di_minus](plots/joint_ma_cross_context_di_minus.png)

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
