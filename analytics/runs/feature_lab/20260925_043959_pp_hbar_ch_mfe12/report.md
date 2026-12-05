# Feature Lab: pp_hbar_ch_mfe12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mfe', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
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
| 1 | `ma_cross_context__adx_slope_5` | 0.01343 | 0.0459 |
| 2 | `ma_geometry_ext__bars_since_px_cross_short` | 0.01191 | 0.1062 |
| 3 | `ma_cross_context__parkinson_20` | 0.01051 | 0.0042 |
| 4 | `ma_geometry__body_to_range` | 0.00892 | 0.0172 |
| 5 | `ma_geometry__lower_wick` | 0.00656 | 0.0000 |
| 6 | `ma_geometry_ext__ribbon_order` | 0.00423 | 0.0000 |
| 7 | `ma_geometry__dist_lag1` | 0.00370 | 0.0344 |
| 8 | `ma_cross_context__range_m1_over_w1` | 0.00328 | 0.0546 |
| 9 | `ma_cross_context__bars_since_low_w1` | 0.00301 | 0.0079 |
| 10 | `ma_cross_context__adx_rank_200` | 0.00289 | 0.0000 |
| 11 | `ma_cross_context__cusum_fill_pos_s` | 0.00287 | 0.0395 |
| 12 | `ma_geometry__approach_gap` | 0.00238 | 0.0248 |
| 13 | `ma_cross_context__bb_width_20` | 0.00234 | 0.0000 |
| 14 | `ma_cross_context__cusum_net_s` | 0.00232 | 0.0665 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__cusum_net_s` | 4.13 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 3.59 ✅ |
| `ma_cross_context__bb_width_20` | 3.28 ✅ |
| `ma_cross_context__parkinson_20` | 2.92 ✅ |
| `ma_geometry__dist_lag1` | 1.70 ✅ |
| `ma_cross_context__adx_rank_200` | 1.62 ✅ |
| `ma_cross_context__adx_slope_5` | 1.55 ✅ |
| `ma_geometry__body_to_range` | 1.39 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.33 ✅ |
| `ma_geometry__lower_wick` | 1.31 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.28 ✅ |
| `ma_geometry__approach_gap` | 1.19 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.19 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01343, top_mi=0.1062, max_vif=4.13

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_geometry_ext_bars_since_px_cross_short](plots/joint_ma_geometry_ext_bars_since_px_cross_short.png)
