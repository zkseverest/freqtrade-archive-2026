# Feature Lab: t2_sol_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **88**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__upper_wick` | 0.01182 | 0.0000 |
| 2 | `ma_geometry_ext__px_vs_xlong` | 0.01119 | 0.0000 |
| 3 | `ma_geometry__slope_short_r2_10` | 0.00947 | 0.0000 |
| 4 | `ma_geometry__dist_pct` | 0.00806 | 0.0018 |
| 5 | `ma_geometry_ext__xlong_slope_20` | 0.00638 | 0.0000 |
| 6 | `ma_geometry_ext__curv_short_5` | 0.00630 | 0.0074 |
| 7 | `ma_geometry__slope_long_r2_20` | 0.00587 | 0.0416 |
| 8 | `ma_geometry__slope_short_streak` | 0.00548 | 0.0000 |
| 9 | `ma_cross_context__adx_28` | 0.00501 | 0.0149 |
| 10 | `ma_cross_context__gap_low_w1_m1` | 0.00496 | 0.0292 |
| 11 | `ma_cross_context__cusum_align_f_s` | 0.00375 | 0.0004 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00344 | 0.0219 |
| 13 | `ma_geometry__dist_std_20` | 0.00310 | 0.0000 |
| 14 | `ma_geometry__bar_range` | 0.00256 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 4.69 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 4.63 ✅ |
| `ma_geometry__dist_pct` | 3.60 ✅ |
| `ma_geometry__slope_short_streak` | 2.72 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.53 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.87 ✅ |
| `ma_geometry__dist_std_20` | 1.45 ✅ |
| `ma_cross_context__adx_28` | 1.39 ✅ |
| `ma_geometry__bar_range` | 1.34 ✅ |
| `ma_geometry__upper_wick` | 1.32 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.21 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.19 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.11 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01182, top_mi=0.0416, max_vif=4.69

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

![joint_ma_geometry_ext_px_vs_xlong](plots/joint_ma_geometry_ext_px_vs_xlong.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
