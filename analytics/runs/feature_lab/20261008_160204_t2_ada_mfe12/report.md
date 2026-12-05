# Feature Lab: t2_ada_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 12, 'long': 48, 'kind': 'ema'}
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
| 1 | `ma_geometry__dist` | 0.02702 | 0.0630 |
| 2 | `ma_geometry__dist_min_20` | 0.02213 | 0.0000 |
| 3 | `ma_cross_context__dist_low_m1` | 0.01958 | 0.0469 |
| 4 | `ma_cross_context__parkinson_20` | 0.01487 | 0.0181 |
| 5 | `ma_cross_context__pos_in_w2` | 0.01014 | 0.0250 |
| 6 | `ma_geometry__dist_max_20` | 0.01012 | 0.0508 |
| 7 | `ma_cross_context__rvol_ratio_10_50` | 0.00841 | 0.0000 |
| 8 | `ma_geometry__lower_wick` | 0.00780 | 0.0000 |
| 9 | `ma_geometry__bar_range` | 0.00572 | 0.0549 |
| 10 | `ma_cross_context__cusum_fill_neg_s` | 0.00463 | 0.0029 |
| 11 | `ma_cross_context__atr_change_10` | 0.00435 | 0.0217 |
| 12 | `ma_geometry__slope_long_10` | 0.00371 | 0.0000 |
| 13 | `ma_cross_context__adx_14` | 0.00301 | 0.0000 |
| 14 | `ma_cross_context__bb_width_20` | 0.00230 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 5.85 ⚠️ |
| `ma_cross_context__parkinson_20` | 4.48 ✅ |
| `ma_geometry__dist_min_20` | 3.74 ✅ |
| `ma_geometry__dist_max_20` | 2.89 ✅ |
| `ma_geometry__dist` | 2.68 ✅ |
| `ma_cross_context__pos_in_w2` | 2.28 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.21 ✅ |
| `ma_cross_context__adx_14` | 2.04 ✅ |
| `ma_cross_context__atr_change_10` | 1.88 ✅ |
| `ma_geometry__slope_long_10` | 1.69 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.52 ✅ |
| `ma_geometry__bar_range` | 1.36 ✅ |
| `ma_geometry__lower_wick` | 1.33 ✅ |
| `ma_cross_context__dist_low_m1` | 1.27 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02702, top_mi=0.0630, max_vif=5.85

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

![joint_ma_cross_context_dist_low_m1](plots/joint_ma_cross_context_dist_low_m1.png)

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)

![joint_ma_geometry_dist_min_20](plots/joint_ma_geometry_dist_min_20.png)
