# Feature Lab: t2_ada_slf24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 12, 'long': 48, 'kind': 'ema'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.01562 | 0.0591 |
| 2 | `ma_geometry__dist` | 0.01293 | 0.0000 |
| 3 | `ma_cross_context__dist_high_w2` | 0.01085 | 0.0303 |
| 4 | `ma_geometry__dist_pct_rank_200` | 0.00774 | 0.0000 |
| 5 | `ma_cross_context__bb_width_20` | 0.00761 | 0.0649 |
| 6 | `ma_cross_context__gap_high_w1_m1` | 0.00694 | 0.0262 |
| 7 | `ma_cross_context__cusum_bars_since_s` | 0.00688 | 0.0349 |
| 8 | `ma_geometry_ext__px_above_short_frac_20` | 0.00685 | 0.0370 |
| 9 | `ma_geometry__upper_wick` | 0.00670 | 0.0000 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00630 | 0.0324 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00585 | 0.0508 |
| 12 | `ma_geometry__n_cross_100` | 0.00443 | 0.0360 |
| 13 | `ma_cross_context__pos_in_w1` | 0.00433 | 0.0004 |
| 14 | `ma_cross_context__cusum_net_f` | 0.00394 | 0.0034 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 3.88 ✅ |
| `ma_cross_context__pos_in_w1` | 3.74 ✅ |
| `ma_cross_context__parkinson_20` | 3.53 ✅ |
| `ma_geometry__dist` | 3.44 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.63 ✅ |
| `ma_cross_context__dist_high_w2` | 1.63 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.52 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.45 ✅ |
| `ma_cross_context__cusum_net_f` | 1.36 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.24 ✅ |
| `ma_geometry__n_cross_100` | 1.22 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.19 ✅ |
| `ma_cross_context__adx_slope_5` | 1.13 ✅ |
| `ma_geometry__upper_wick` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01562, top_mi=0.0649, max_vif=3.88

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

![joint_ma_cross_context_dist_high_w2](plots/joint_ma_cross_context_dist_high_w2.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_dist](plots/joint_ma_geometry_dist.png)
