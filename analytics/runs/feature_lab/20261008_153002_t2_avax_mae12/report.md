# Feature Lab: t2_avax_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `AVAX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__prev_state_len` | 0.01601 | 0.0000 |
| 2 | `ma_geometry__slope_long_10` | 0.01557 | 0.0000 |
| 3 | `ma_cross_context__dist_high_w1` | 0.01495 | 0.0162 |
| 4 | `ma_cross_context__parkinson_20` | 0.01221 | 0.0164 |
| 5 | `ma_geometry_ext__ribbon_width` | 0.00744 | 0.0000 |
| 6 | `ma_geometry__dist_std_20` | 0.00688 | 0.0443 |
| 7 | `ma_geometry__approach_gap` | 0.00673 | 0.0627 |
| 8 | `ma_cross_context__bb_width_20` | 0.00651 | 0.0525 |
| 9 | `ma_geometry_ext__dist_curv_10` | 0.00582 | 0.0000 |
| 10 | `ma_cross_context__adx_rank_200` | 0.00567 | 0.0154 |
| 11 | `ma_geometry__dist_lag1` | 0.00500 | 0.0139 |
| 12 | `ma_geometry__dist_pct_rank_200` | 0.00491 | 0.0000 |
| 13 | `ma_cross_context__cusum_fill_neg_s` | 0.00417 | 0.0375 |
| 14 | `ma_geometry__lower_wick` | 0.00416 | 0.0424 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 7.44 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.95 ⚠️ |
| `ma_geometry_ext__dist_curv_10` | 3.08 ✅ |
| `ma_geometry__dist_std_20` | 2.87 ✅ |
| `ma_geometry__dist_lag1` | 2.63 ✅ |
| `ma_cross_context__dist_high_w1` | 2.37 ✅ |
| `ma_geometry__slope_long_10` | 1.79 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.64 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.55 ✅ |
| `ma_cross_context__adx_rank_200` | 1.41 ✅ |
| `ma_geometry__prev_state_len` | 1.34 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.27 ✅ |
| `ma_geometry__approach_gap` | 1.23 ✅ |
| `ma_geometry__lower_wick` | 1.16 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01601, top_mi=0.0627, max_vif=7.44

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

![joint_ma_cross_context_dist_high_w1](plots/joint_ma_cross_context_dist_high_w1.png)

![joint_ma_geometry_prev_state_len](plots/joint_ma_geometry_prev_state_len.png)

![joint_ma_geometry_slope_long_10](plots/joint_ma_geometry_slope_long_10.png)
