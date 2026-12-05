# Feature Lab: t2_sol_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 12, 'long': 48, 'kind': 'ema'}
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
| 1 | `ma_cross_context__range_w1` | 0.02384 | 0.0537 |
| 2 | `ma_cross_context__parkinson_20` | 0.02134 | 0.0170 |
| 3 | `ma_cross_context__dist_low_w2` | 0.01730 | 0.0182 |
| 4 | `ma_cross_context__adx_rank_200` | 0.01515 | 0.0006 |
| 5 | `ma_geometry__dist_z_50` | 0.01125 | 0.0025 |
| 6 | `ma_cross_context__gap_high_w1_m1` | 0.00955 | 0.0004 |
| 7 | `ma_cross_context__di_minus` | 0.00913 | 0.0378 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00728 | 0.0003 |
| 9 | `ma_cross_context__adx_28` | 0.00667 | 0.0147 |
| 10 | `ma_cross_context__cusum_align_f_s` | 0.00648 | 0.0027 |
| 11 | `ma_geometry__bar_range` | 0.00542 | 0.0031 |
| 12 | `ma_cross_context__bb_width_20` | 0.00539 | 0.0045 |
| 13 | `ma_geometry__dist_lag5` | 0.00382 | 0.0000 |
| 14 | `ma_geometry__n_cross_100` | 0.00362 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 3.91 ✅ |
| `ma_geometry__dist_z_50` | 3.35 ✅ |
| `ma_cross_context__parkinson_20` | 3.30 ✅ |
| `ma_cross_context__di_minus` | 2.93 ✅ |
| `ma_geometry__dist_lag5` | 2.60 ✅ |
| `ma_cross_context__dist_low_w2` | 1.98 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.89 ✅ |
| `ma_cross_context__adx_28` | 1.70 ✅ |
| `ma_cross_context__adx_rank_200` | 1.49 ✅ |
| `ma_cross_context__range_w1` | 1.41 ✅ |
| `ma_geometry__n_cross_100` | 1.28 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.19 ✅ |
| `ma_geometry__bar_range` | 1.19 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02384, top_mi=0.0537, max_vif=3.91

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

![joint_ma_cross_context_dist_low_w2](plots/joint_ma_cross_context_dist_low_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)
