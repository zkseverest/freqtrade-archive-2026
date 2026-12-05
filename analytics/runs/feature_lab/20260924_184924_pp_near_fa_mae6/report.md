# Feature Lab: pp_near_fa_mae6

**Target:** `ma_cross_quality` {'horizon': 6, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **13**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.01905 | 0.0099 |
| 2 | `ma_cross_context__dist_low_w1` | 0.00992 | 0.0197 |
| 3 | `ma_cross_context__rvol_ratio_10_50` | 0.00886 | 0.0296 |
| 4 | `ma_cross_context__pos_in_m1` | 0.00818 | 0.0195 |
| 5 | `ma_geometry__slope_short_r2_10` | 0.00743 | 0.0152 |
| 6 | `ma_cross_context__bars_since_high_w1` | 0.00701 | 0.0144 |
| 7 | `ma_geometry__dist_max_20` | 0.00614 | 0.0133 |
| 8 | `ma_geometry__bar_range` | 0.00591 | 0.0807 |
| 9 | `ma_geometry__upper_wick` | 0.00568 | 0.0000 |
| 10 | `ma_cross_context__range_m1_over_w1` | 0.00536 | 0.0257 |
| 11 | `ma_cross_context__atr_ratio_7_28` | 0.00473 | 0.0123 |
| 12 | `ma_cross_context__pos_in_w2` | 0.00434 | 0.0101 |
| 13 | `ma_cross_context__gap_low_w1_m1` | 0.00428 | 0.0245 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 7.83 ⚠️ |
| `ma_cross_context__pos_in_w2` | 4.45 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 3.99 ✅ |
| `ma_cross_context__dist_low_w1` | 2.62 ✅ |
| `ma_cross_context__range_m1_over_w1` | 2.28 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.04 ✅ |
| `ma_geometry__dist_max_20` | 2.00 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.93 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.91 ✅ |
| `ma_geometry__bar_range` | 1.26 ✅ |
| `ma_cross_context__parkinson_20` | 1.16 ✅ |
| `ma_geometry__upper_wick` | 1.10 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=13, top_perm=0.01905, top_mi=0.0807, max_vif=7.83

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

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_rvol_ratio_10_50](plots/joint_ma_cross_context_rvol_ratio_10_50.png)
