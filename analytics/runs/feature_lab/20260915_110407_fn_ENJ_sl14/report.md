# Feature Lab: fn_ENJ_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'margin', 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `ENJ/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **93**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__dist_pct_rank_200` | 0.02562 | 0.0013 |
| 2 | `ma_cross_context__adx_slope_5` | 0.01445 | 0.0600 |
| 3 | `ma_cross_context__parkinson_20` | 0.01186 | 0.0272 |
| 4 | `ma_cross_context__vol_rank_200` | 0.00995 | 0.0607 |
| 5 | `ma_geometry__dist_z_50` | 0.00805 | 0.0231 |
| 6 | `ma_cross_context__dist_low_m1` | 0.00805 | 0.0755 |
| 7 | `ma_geometry__slope_short_streak` | 0.00759 | 0.0009 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00492 | 0.0336 |
| 9 | `ma_geometry__slope_long_20` | 0.00374 | 0.0513 |
| 10 | `ma_geometry__dist_max_20` | 0.00370 | 0.0004 |
| 11 | `ma_geometry__upper_wick` | 0.00359 | 0.0155 |
| 12 | `ma_geometry__body_to_range` | 0.00325 | 0.0278 |
| 13 | `ma_geometry_ext__xlong_slope_20` | 0.00312 | 0.0226 |
| 14 | `ma_cross_context__gap_low_w1_m1` | 0.00303 | 0.0212 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__gap_low_w1_m1` | 4.95 ✅ |
| `ma_geometry__dist_z_50` | 4.66 ✅ |
| `ma_geometry__slope_long_20` | 4.62 ✅ |
| `ma_cross_context__dist_low_m1` | 4.46 ✅ |
| `ma_geometry__dist_max_20` | 3.15 ✅ |
| `ma_geometry__slope_short_streak` | 2.59 ✅ |
| `ma_cross_context__vol_rank_200` | 2.32 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.16 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.98 ✅ |
| `ma_cross_context__parkinson_20` | 1.48 ✅ |
| `ma_cross_context__adx_slope_5` | 1.25 ✅ |
| `ma_geometry__upper_wick` | 1.23 ✅ |
| `ma_geometry__body_to_range` | 1.22 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.19 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02562, top_mi=0.0755, max_vif=4.95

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

![joint_ma_geometry_dist_pct_rank_200](plots/joint_ma_geometry_dist_pct_rank_200.png)
