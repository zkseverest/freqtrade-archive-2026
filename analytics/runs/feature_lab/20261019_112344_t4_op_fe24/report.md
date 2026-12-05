# Feature Lab: t4_op_fe24

**Target:** `ma_cross_path` {'horizon': 24, 'mode': 'fwd_eff', 'short': 10, 'long': 40, 'kind': 'ema'}
**Pair:** `OP/USDT:USDT` | **TF:** `2h` | **Range:** `20230101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **91**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__cusum_align_f_s` | 0.01374 | 0.0561 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01221 | 0.0570 |
| 3 | `ma_geometry__dist_max_20` | 0.00787 | 0.0000 |
| 4 | `ma_geometry__dist_std_20` | 0.00670 | 0.0000 |
| 5 | `ma_geometry_ext__ribbon_width` | 0.00546 | 0.0373 |
| 6 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00521 | 0.0000 |
| 7 | `ma_geometry__upper_wick` | 0.00495 | 0.0000 |
| 8 | `ma_geometry__approach_gap` | 0.00473 | 0.0231 |
| 9 | `ma_geometry__n_cross_100` | 0.00459 | 0.0000 |
| 10 | `ma_geometry__efficiency_20` | 0.00429 | 0.0000 |
| 11 | `ma_geometry__dist_lag1` | 0.00417 | 0.0000 |
| 12 | `ma_geometry_ext__bars_to_cross_est` | 0.00382 | 0.0000 |
| 13 | `ma_geometry__dist_pct_rank_200` | 0.00344 | 0.0370 |
| 14 | `ma_geometry_ext__px_above_short_frac_20` | 0.00318 | 0.0393 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_max_20` | 2.81 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 2.61 ✅ |
| `ma_geometry__approach_gap` | 2.25 ✅ |
| `ma_geometry__dist_std_20` | 2.07 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 2.05 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.81 ✅ |
| `ma_geometry__dist_lag1` | 1.70 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.55 ✅ |
| `ma_geometry__n_cross_100` | 1.51 ✅ |
| `ma_geometry__efficiency_20` | 1.42 ✅ |
| `ma_cross_context__vol_rank_200` | 1.30 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.12 ✅ |
| `ma_geometry__upper_wick` | 1.09 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.06 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01374, top_mi=0.0570, max_vif=2.81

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

![joint_ma_cross_context_cusum_align_f_s](plots/joint_ma_cross_context_cusum_align_f_s.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_dist_max_20](plots/joint_ma_geometry_dist_max_20.png)
