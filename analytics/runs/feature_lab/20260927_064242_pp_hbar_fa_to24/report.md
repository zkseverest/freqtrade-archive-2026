# Feature Lab: pp_hbar_fa_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **98**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.01848 | 0.0258 |
| 2 | `ma_cross_context__range_w1` | 0.00829 | 0.0033 |
| 3 | `ma_geometry__dist_lag1` | 0.00822 | 0.0083 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00753 | 0.0025 |
| 5 | `ma_cross_context__dist_high_w2` | 0.00724 | 0.0128 |
| 6 | `ma_cross_context__rvol_ratio_10_50` | 0.00672 | 0.0074 |
| 7 | `ma_geometry__bar_range` | 0.00574 | 0.0030 |
| 8 | `ma_geometry__body_to_range` | 0.00551 | 0.0000 |
| 9 | `ma_cross_context__cusum_fill_neg_f` | 0.00473 | 0.0083 |
| 10 | `ma_cross_context__vol_rank_200` | 0.00470 | 0.0205 |
| 11 | `ma_cross_context__dist_high_w1` | 0.00451 | 0.0060 |
| 12 | `ma_cross_context__cusum_rate_96` | 0.00422 | 0.0422 |
| 13 | `ma_geometry__bar_above_long` | 0.00387 | 0.0085 |
| 14 | `ma_cross_context__bb_width_20` | 0.00363 | 0.0147 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 3.55 ✅ |
| `ma_cross_context__parkinson_20` | 3.55 ✅ |
| `ma_cross_context__dist_high_w1` | 2.72 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.30 ✅ |
| `ma_cross_context__vol_rank_200` | 2.17 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.16 ✅ |
| `ma_geometry__bar_above_long` | 2.08 ✅ |
| `ma_cross_context__range_w1` | 2.05 ✅ |
| `ma_geometry__dist_lag1` | 1.95 ✅ |
| `ma_cross_context__dist_high_w2` | 1.91 ✅ |
| `ma_geometry__bar_range` | 1.36 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.34 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.27 ✅ |
| `ma_geometry__body_to_range` | 1.12 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01848, top_mi=0.0422, max_vif=3.55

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

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_geometry_dist_lag1](plots/joint_ma_geometry_dist_lag1.png)
