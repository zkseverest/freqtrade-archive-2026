# Feature Lab: fn3_ETH_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'short': 10, 'long': 50, 'kind': 'wma', 'tp_mult': 5.0}
**Pair:** `ETH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **92**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02127 | 0.0336 |
| 2 | `ma_cross_context__parkinson_20` | 0.01841 | 0.0120 |
| 3 | `ma_cross_context__gap_high_w1_m1` | 0.01565 | 0.0100 |
| 4 | `ma_geometry__slope_short_r2_10` | 0.01379 | 0.0147 |
| 5 | `ma_geometry_ext__dist_reg_r2_10` | 0.00999 | 0.0090 |
| 6 | `ma_cross_context__bars_since_high_w1` | 0.00725 | 0.0186 |
| 7 | `ma_geometry__dist_std_20` | 0.00695 | 0.0393 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00574 | 0.0022 |
| 9 | `ma_geometry_ext__px_vs_xlong` | 0.00521 | 0.0194 |
| 10 | `ma_geometry__dist_lag1` | 0.00484 | 0.0293 |
| 11 | `ma_geometry__body_to_range` | 0.00473 | 0.0000 |
| 12 | `ma_cross_context__di_minus` | 0.00417 | 0.0226 |
| 13 | `ma_cross_context__di_plus` | 0.00374 | 0.0151 |
| 14 | `ma_geometry_ext__ribbon_order` | 0.00373 | 0.0276 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_short_r2_10` | 4.39 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 4.28 ✅ |
| `ma_geometry_ext__px_vs_xlong` | 3.77 ✅ |
| `ma_cross_context__vol_rank_200` | 2.86 ✅ |
| `ma_cross_context__di_minus` | 2.36 ✅ |
| `ma_geometry_ext__ribbon_order` | 2.32 ✅ |
| `ma_geometry__dist_lag1` | 2.32 ✅ |
| `ma_cross_context__vol_x_adx` | 2.25 ✅ |
| `ma_cross_context__di_plus` | 2.21 ✅ |
| `ma_cross_context__parkinson_20` | 1.57 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.46 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.41 ✅ |
| `ma_geometry__dist_std_20` | 1.32 ✅ |
| `ma_geometry__body_to_range` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02127, top_mi=0.0393, max_vif=4.39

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

![joint_ma_cross_context_gap_high_w1_m1](plots/joint_ma_cross_context_gap_high_w1_m1.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
