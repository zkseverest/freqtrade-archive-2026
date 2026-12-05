# Feature Lab: pp_hbar_ch_mfe24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `HBAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **126**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__parkinson_20` | 0.03506 | 0.1017 |
| 2 | `ma_cross_context__adx_change_1` | 0.02216 | 0.0358 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.01073 | 0.0436 |
| 4 | `ma_geometry__dist_max_20` | 0.00804 | 0.0564 |
| 5 | `ma_geometry__lower_wick` | 0.00747 | 0.0000 |
| 6 | `ma_cross_context__cusum_fill_pos_s` | 0.00697 | 0.0262 |
| 7 | `ma_cross_context__cusum_net_s` | 0.00688 | 0.0801 |
| 8 | `ma_cross_context__adx_rank_200` | 0.00674 | 0.0775 |
| 9 | `ma_geometry_ext__bars_to_cross_est` | 0.00621 | 0.0362 |
| 10 | `ma_geometry__body_to_range` | 0.00595 | 0.0000 |
| 11 | `ma_geometry_ext__px_vs_xlong` | 0.00590 | 0.0130 |
| 12 | `ma_geometry__dist_lag1` | 0.00499 | 0.0624 |
| 13 | `ma_geometry__dist_lag5` | 0.00469 | 0.0747 |
| 14 | `ma_geometry__body` | 0.00332 | 0.0247 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 6.73 ⚠️ |
| `ma_cross_context__cusum_net_s` | 4.55 ✅ |
| `ma_geometry__dist_lag1` | 3.91 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 3.87 ✅ |
| `ma_geometry__dist_max_20` | 3.42 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 2.70 ✅ |
| `ma_geometry__body` | 1.92 ✅ |
| `ma_cross_context__adx_change_1` | 1.38 ✅ |
| `ma_geometry__lower_wick` | 1.38 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.36 ✅ |
| `ma_geometry__body_to_range` | 1.27 ✅ |
| `ma_cross_context__adx_rank_200` | 1.26 ✅ |
| `ma_cross_context__parkinson_20` | 1.23 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.08 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03506, top_mi=0.1017, max_vif=6.73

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
