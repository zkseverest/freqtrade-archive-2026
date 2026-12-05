# Feature Lab: t2_sol_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 12, 'long': 48, 'kind': 'ema'}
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
| 1 | `ma_geometry__slope_long_r2_20` | 0.02643 | 0.0772 |
| 2 | `ma_geometry__upper_wick` | 0.01647 | 0.0009 |
| 3 | `ma_cross_context__cusum_net_f` | 0.01133 | 0.0263 |
| 4 | `ma_geometry_ext__ribbon_width` | 0.00978 | 0.0113 |
| 5 | `ma_cross_context__range_w1` | 0.00796 | 0.0550 |
| 6 | `ma_geometry__dist_std_20` | 0.00737 | 0.0000 |
| 7 | `ma_cross_context__bb_width_rank_200` | 0.00733 | 0.0186 |
| 8 | `ma_cross_context__parkinson_20` | 0.00662 | 0.0329 |
| 9 | `ma_geometry__slope_short_r2_10` | 0.00437 | 0.0393 |
| 10 | `ma_cross_context__vol_rank_200` | 0.00362 | 0.0643 |
| 11 | `ma_cross_context__cusum_fill_pos_f` | 0.00354 | 0.0313 |
| 12 | `ma_geometry__dist_lag1` | 0.00306 | 0.0082 |
| 13 | `ma_geometry_ext__px_vs_mid` | 0.00287 | 0.0061 |
| 14 | `ma_geometry__dist_min_20` | 0.00246 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 5.38 ⚠️ |
| `ma_geometry__dist_lag1` | 3.55 ✅ |
| `ma_cross_context__cusum_net_f` | 3.40 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.27 ✅ |
| `ma_cross_context__vol_rank_200` | 3.14 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 3.06 ✅ |
| `ma_geometry__dist_min_20` | 2.29 ✅ |
| `ma_geometry__dist_std_20` | 2.28 ✅ |
| `ma_cross_context__parkinson_20` | 1.54 ✅ |
| `ma_cross_context__range_w1` | 1.37 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.29 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.25 ✅ |
| `ma_geometry__upper_wick` | 1.13 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02643, top_mi=0.0772, max_vif=5.38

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

![joint_ma_cross_context_cusum_net_f](plots/joint_ma_cross_context_cusum_net_f.png)

![joint_ma_geometry_slope_long_r2_20](plots/joint_ma_geometry_slope_long_r2_20.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
