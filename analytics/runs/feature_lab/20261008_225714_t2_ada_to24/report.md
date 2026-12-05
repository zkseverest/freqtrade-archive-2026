# Feature Lab: t2_ada_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.5, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 12, 'long': 48, 'kind': 'ema'}
**Pair:** `ADA/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.03425 | 0.0800 |
| 2 | `ma_geometry_ext__ribbon_width` | 0.01415 | 0.0019 |
| 3 | `ma_geometry_ext__slope_short_std_20` | 0.01041 | 0.0041 |
| 4 | `ma_cross_context__gap_high_w1_m1` | 0.00893 | 0.0584 |
| 5 | `ma_cross_context__vol_rank_200` | 0.00879 | 0.0680 |
| 6 | `ma_cross_context__adx_slope_5` | 0.00622 | 0.0339 |
| 7 | `ma_cross_context__cusum_fill_neg_s` | 0.00605 | 0.0094 |
| 8 | `ma_geometry_ext__curv_short_5` | 0.00543 | 0.0340 |
| 9 | `ma_geometry__n_cross_100` | 0.00481 | 0.0211 |
| 10 | `ma_cross_context__cusum_bars_since_s` | 0.00457 | 0.0651 |
| 11 | `ma_cross_context__atr_ratio_7_28` | 0.00406 | 0.0032 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00352 | 0.0149 |
| 13 | `ma_cross_context__cusum_fill_pos_f` | 0.00351 | 0.0385 |
| 14 | `ma_geometry__dist_max_20` | 0.00284 | 0.0454 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__vol_rank_200` | 2.23 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 2.12 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 2.06 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 2.03 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.83 ✅ |
| `ma_geometry__dist_max_20` | 1.61 ✅ |
| `ma_cross_context__parkinson_20` | 1.53 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.53 ✅ |
| `ma_geometry__n_cross_100` | 1.43 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.39 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.30 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.29 ✅ |
| `ma_cross_context__adx_slope_5` | 1.26 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.25 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03425, top_mi=0.0800, max_vif=2.23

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)

![joint_ma_geometry_ext_slope_short_std_20](plots/joint_ma_geometry_ext_slope_short_std_20.png)
