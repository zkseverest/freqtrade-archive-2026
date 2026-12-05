# Feature Lab: zec4_e520_mae_h24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
**Pair:** `ZEC/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **94**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__curv_short_5` | 0.02081 | 0.0251 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01941 | 0.0305 |
| 3 | `ma_cross_context__range_w1` | 0.01782 | 0.0070 |
| 4 | `ma_cross_context__rvol_ratio_10_50` | 0.01282 | 0.0004 |
| 5 | `ma_cross_context__atr_ratio_7_28` | 0.01090 | 0.0182 |
| 6 | `ma_cross_context__parkinson_20` | 0.01080 | 0.0164 |
| 7 | `ma_geometry__approach_gap` | 0.00957 | 0.0074 |
| 8 | `ma_cross_context__cusum_align_f_s` | 0.00703 | 0.0070 |
| 9 | `ma_geometry_ext__bars_to_cross_est` | 0.00361 | 0.0276 |
| 10 | `ma_geometry_ext__atr_vs_dist` | 0.00357 | 0.0194 |
| 11 | `ma_geometry__n_cross_100` | 0.00333 | 0.0176 |
| 12 | `ma_cross_context__dist_low_m1` | 0.00322 | 0.0069 |
| 13 | `ma_geometry_ext__dist_reg_r2_10` | 0.00322 | 0.0078 |
| 14 | `ma_geometry__dist_lag3` | 0.00314 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__bars_to_cross_est` | 3.64 ✅ |
| `ma_geometry__dist_lag3` | 3.29 ✅ |
| `ma_geometry_ext__curv_short_5` | 3.24 ✅ |
| `ma_geometry__approach_gap` | 2.52 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.26 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 2.19 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.86 ✅ |
| `ma_cross_context__vol_rank_200` | 1.68 ✅ |
| `ma_cross_context__range_w1` | 1.44 ✅ |
| `ma_cross_context__parkinson_20` | 1.29 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.18 ✅ |
| `ma_cross_context__dist_low_m1` | 1.17 ✅ |
| `ma_geometry__n_cross_100` | 1.08 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02081, top_mi=0.0305, max_vif=3.64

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

![joint_ma_cross_context_range_w1](plots/joint_ma_cross_context_range_w1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)
