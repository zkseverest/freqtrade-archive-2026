# Feature Lab: zec2h_e520_sl14_h24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'short': 5, 'long': 20, 'kind': 'ema'}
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
| 1 | `ma_geometry_ext__curv_short_5` | 0.02103 | 0.0339 |
| 2 | `ma_cross_context__parkinson_20` | 0.01452 | 0.0242 |
| 3 | `ma_cross_context__vol_rank_200` | 0.01103 | 0.0346 |
| 4 | `ma_geometry__px_vs_long_pct` | 0.01060 | 0.0000 |
| 5 | `ma_cross_context__range_w1` | 0.00997 | 0.0081 |
| 6 | `ma_geometry_ext__bars_to_cross_est` | 0.00877 | 0.0255 |
| 7 | `ma_cross_context__atr_ratio_7_28` | 0.00700 | 0.0107 |
| 8 | `ma_geometry__approach_gap` | 0.00624 | 0.0035 |
| 9 | `ma_cross_context__rvol_ratio_10_50` | 0.00513 | 0.0095 |
| 10 | `ma_geometry_ext__dist_reg_r2_10` | 0.00445 | 0.0064 |
| 11 | `ma_cross_context__dist_low_m1` | 0.00420 | 0.0085 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00400 | 0.0028 |
| 13 | `ma_geometry__body` | 0.00359 | 0.0000 |
| 14 | `ma_geometry__dist_lag5` | 0.00249 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__curv_short_5` | 4.97 ✅ |
| `ma_geometry__dist_lag5` | 4.89 ✅ |
| `ma_geometry__px_vs_long_pct` | 3.80 ✅ |
| `ma_geometry__body` | 2.99 ✅ |
| `ma_cross_context__vol_rank_200` | 2.43 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 2.30 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.08 ✅ |
| `ma_geometry__approach_gap` | 2.01 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.89 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.84 ✅ |
| `ma_cross_context__range_w1` | 1.44 ✅ |
| `ma_cross_context__dist_low_m1` | 1.31 ✅ |
| `ma_cross_context__parkinson_20` | 1.29 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02103, top_mi=0.0346, max_vif=4.97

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)
