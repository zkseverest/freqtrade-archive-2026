# Feature Lab: fn_ETH_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'margin', 'short': 10, 'long': 50, 'kind': 'wma'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.07200 | 0.0587 |
| 2 | `ma_geometry__slope_short_r2_10` | 0.01556 | 0.0523 |
| 3 | `ma_cross_context__gap_low_w1_m1` | 0.01378 | 0.0232 |
| 4 | `ma_geometry_ext__bars_to_cross_est` | 0.00967 | 0.0243 |
| 5 | `ma_geometry__dist` | 0.00963 | 0.0339 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00840 | 0.0214 |
| 7 | `ma_cross_context__pos_in_m1` | 0.00702 | 0.0402 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00672 | 0.0117 |
| 9 | `ma_geometry_ext__px_vs_xlong` | 0.00665 | 0.0333 |
| 10 | `ma_cross_context__bars_since_high_w1` | 0.00605 | 0.0240 |
| 11 | `ma_geometry_ext__dist_reg_r2_10` | 0.00589 | 0.0538 |
| 12 | `ma_cross_context__gap_high_w1_m1` | 0.00373 | 0.0189 |
| 13 | `ma_cross_context__dist_high_w2` | 0.00255 | 0.0208 |
| 14 | `ma_geometry__dist_std_20` | 0.00254 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__pos_in_m1` | 9.67 ⚠️ |
| `ma_geometry_ext__px_vs_xlong` | 4.63 ✅ |
| `ma_geometry__slope_short_r2_10` | 4.38 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 4.37 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 4.33 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 3.70 ✅ |
| `ma_cross_context__bb_width_rank_200` | 3.37 ✅ |
| `ma_cross_context__vol_rank_200` | 3.17 ✅ |
| `ma_cross_context__dist_high_w2` | 3.17 ✅ |
| `ma_cross_context__vol_x_adx` | 2.39 ✅ |
| `ma_geometry__dist` | 2.07 ✅ |
| `ma_geometry__dist_std_20` | 1.55 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.33 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.02 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.07200, top_mi=0.0587, max_vif=9.67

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

![joint_ma_cross_context_gap_low_w1_m1](plots/joint_ma_cross_context_gap_low_w1_m1.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_slope_short_r2_10](plots/joint_ma_geometry_slope_short_r2_10.png)
