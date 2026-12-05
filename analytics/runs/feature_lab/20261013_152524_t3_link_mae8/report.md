# Feature Lab: t3_link_mae8

**Target:** `ma_cross_quality` {'horizon': 8, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_geometry__dist_min_20` | 0.02101 | 0.0009 |
| 2 | `ma_geometry__upper_wick` | 0.01469 | 0.0605 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.01337 | 0.0140 |
| 4 | `ma_cross_context__atr_change_10` | 0.01119 | 0.0687 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.01075 | 0.0208 |
| 6 | `ma_cross_context__bb_width_20` | 0.00877 | 0.0409 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00861 | 0.0436 |
| 8 | `ma_geometry_ext__px_above_short_frac_20` | 0.00548 | 0.0357 |
| 9 | `ma_geometry_ext__xlong_slope_20` | 0.00478 | 0.0118 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00426 | 0.0283 |
| 11 | `ma_cross_context__pos_in_w2` | 0.00398 | 0.0121 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00397 | 0.0209 |
| 13 | `ma_geometry__prev_state_len` | 0.00359 | 0.0130 |
| 14 | `ma_geometry_ext__curv_short_5` | 0.00289 | 0.0603 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__atr_ratio_7_28` | 3.62 ✅ |
| `ma_cross_context__atr_change_10` | 3.33 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 3.31 ✅ |
| `ma_geometry__dist_min_20` | 2.50 ✅ |
| `ma_cross_context__pos_in_w2` | 2.26 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.22 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.20 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.10 ✅ |
| `ma_cross_context__bb_width_20` | 1.89 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.70 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.69 ✅ |
| `ma_cross_context__adx_slope_5` | 1.39 ✅ |
| `ma_geometry__prev_state_len` | 1.21 ✅ |
| `ma_geometry__upper_wick` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02101, top_mi=0.0687, max_vif=3.62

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

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)

![joint_ma_geometry_dist_min_20](plots/joint_ma_geometry_dist_min_20.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
