# Feature Lab: pp_bch_fa_to24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'timeout', 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.01934 | 0.0256 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01172 | 0.0249 |
| 3 | `ma_cross_context__cusum_fill_pos_f` | 0.00744 | 0.0252 |
| 4 | `ma_cross_context__bb_width_20` | 0.00702 | 0.0256 |
| 5 | `ma_geometry__dist_lag1` | 0.00558 | 0.0093 |
| 6 | `ma_geometry__prev_state_len` | 0.00506 | 0.0393 |
| 7 | `ma_geometry__dist_pct` | 0.00444 | 0.0000 |
| 8 | `ma_cross_context__di_plus` | 0.00427 | 0.0151 |
| 9 | `ma_geometry_ext__dist_reg_slope_10` | 0.00420 | 0.0070 |
| 10 | `ma_geometry__dist_std_20` | 0.00376 | 0.0000 |
| 11 | `ma_cross_context__adx_28` | 0.00372 | 0.0109 |
| 12 | `ma_geometry__bar_above_long` | 0.00359 | 0.0000 |
| 13 | `ma_cross_context__range_m1_over_w1` | 0.00231 | 0.0121 |
| 14 | `ma_geometry__dist_max_20` | 0.00225 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__bb_width_20` | 4.00 ✅ |
| `ma_cross_context__parkinson_20` | 3.70 ✅ |
| `ma_geometry__dist_max_20` | 3.19 ✅ |
| `ma_geometry__bar_above_long` | 2.86 ✅ |
| `ma_geometry_ext__dist_reg_slope_10` | 2.49 ✅ |
| `ma_geometry__dist_pct` | 2.20 ✅ |
| `ma_geometry__dist_std_20` | 2.17 ✅ |
| `ma_cross_context__di_plus` | 1.99 ✅ |
| `ma_geometry__dist_lag1` | 1.97 ✅ |
| `ma_cross_context__vol_rank_200` | 1.96 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.39 ✅ |
| `ma_cross_context__adx_28` | 1.39 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.25 ✅ |
| `ma_geometry__prev_state_len` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01934, top_mi=0.0393, max_vif=4.00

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

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
