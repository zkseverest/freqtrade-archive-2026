# Feature Lab: pp_bch_fa_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_rank_200` | 0.01475 | 0.1537 |
| 2 | `ma_cross_context__atr_ratio_7_28` | 0.01111 | 0.0400 |
| 3 | `ma_cross_context__dist_high_m1` | 0.01012 | 0.0572 |
| 4 | `ma_geometry__dist_z_50` | 0.00964 | 0.0124 |
| 5 | `ma_geometry__dist_max_20` | 0.00748 | 0.0191 |
| 6 | `ma_cross_context__parkinson_20` | 0.00709 | 0.8072 |
| 7 | `ma_geometry__dist_pct` | 0.00678 | 0.0895 |
| 8 | `ma_cross_context__pos_in_m1` | 0.00644 | 0.0369 |
| 9 | `ma_cross_context__adx_rank_200` | 0.00612 | 0.0325 |
| 10 | `ma_cross_context__pos_in_w1` | 0.00543 | 0.0365 |
| 11 | `ma_geometry__upper_wick` | 0.00460 | 0.0210 |
| 12 | `ma_geometry__slope_long_r2_20` | 0.00455 | 0.0145 |
| 13 | `ma_geometry__dist_lag5` | 0.00336 | 0.0274 |
| 14 | `ma_geometry_ext__px_above_long_frac_50` | 0.00290 | 0.0218 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 7.89 ⚠️ |
| `ma_geometry_ext__px_above_long_frac_50` | 6.36 ⚠️ |
| `ma_cross_context__pos_in_m1` | 4.46 ✅ |
| `ma_cross_context__dist_high_m1` | 3.61 ✅ |
| `ma_geometry__dist_pct` | 2.61 ✅ |
| `ma_cross_context__pos_in_w1` | 2.45 ✅ |
| `ma_geometry__dist_max_20` | 1.98 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.92 ✅ |
| `ma_geometry__dist_lag5` | 1.65 ✅ |
| `ma_cross_context__parkinson_20` | 1.51 ✅ |
| `ma_cross_context__adx_rank_200` | 1.35 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.17 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.12 ✅ |
| `ma_geometry__upper_wick` | 1.09 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01475, top_mi=0.8072, max_vif=7.89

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

![joint_ma_cross_context_atr_ratio_7_28](plots/joint_ma_cross_context_atr_ratio_7_28.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_dist_high_m1](plots/joint_ma_cross_context_dist_high_m1.png)
