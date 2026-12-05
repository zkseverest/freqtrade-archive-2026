# Feature Lab: pp_hbar_ch_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 20, 'long': 100, 'kind': 'ema'}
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
| 1 | `ma_geometry__upper_wick` | 0.02051 | 0.0306 |
| 2 | `ma_geometry__dist_z_50` | 0.01643 | 0.0647 |
| 3 | `ma_cross_context__bb_width_rank_200` | 0.01539 | 0.0991 |
| 4 | `ma_cross_context__dist_high_m1` | 0.01409 | 0.0042 |
| 5 | `ma_geometry__close_pos_in_bar` | 0.01260 | 0.0564 |
| 6 | `ma_geometry__slope_long_10` | 0.00630 | 0.0041 |
| 7 | `ma_cross_context__expansion_age` | 0.00585 | 0.0276 |
| 8 | `ma_geometry_ext__xlong_slope_20` | 0.00561 | 0.1140 |
| 9 | `ma_cross_context__cusum_fill_neg_f` | 0.00465 | 0.0829 |
| 10 | `ma_cross_context__cusum_fill_pos_s` | 0.00461 | 0.0241 |
| 11 | `ma_cross_context__parkinson_20` | 0.00353 | 0.2427 |
| 12 | `ma_geometry__n_cross_100` | 0.00323 | 0.0385 |
| 13 | `ma_cross_context__cusum_fill_neg_s` | 0.00282 | 0.0261 |
| 14 | `ma_cross_context__dist_low_m1` | 0.00252 | 0.0848 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_z_50` | 4.02 ✅ |
| `ma_geometry__slope_long_10` | 3.73 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 2.27 ✅ |
| `ma_cross_context__dist_low_m1` | 1.65 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.63 ✅ |
| `ma_cross_context__cusum_fill_neg_s` | 1.62 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.58 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.56 ✅ |
| `ma_cross_context__dist_high_m1` | 1.50 ✅ |
| `ma_cross_context__expansion_age` | 1.45 ✅ |
| `ma_cross_context__parkinson_20` | 1.40 ✅ |
| `ma_cross_context__cusum_fill_neg_f` | 1.24 ✅ |
| `ma_geometry__upper_wick` | 1.24 ✅ |
| `ma_geometry__n_cross_100` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02051, top_mi=0.2427, max_vif=4.02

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_geometry_dist_z_50](plots/joint_ma_geometry_dist_z_50.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
