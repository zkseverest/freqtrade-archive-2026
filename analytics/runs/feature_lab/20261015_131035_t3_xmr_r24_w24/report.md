# Feature Lab: t3_xmr_r24_w24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 2.0, 'tp_mult': 6.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `XMR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **96**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry_ext__dist_reg_r2_10` | 0.01696 | 0.0015 |
| 2 | `ma_cross_context__vol_rank_200` | 0.01288 | 0.0730 |
| 3 | `ma_cross_context__atr_change_10` | 0.01132 | 0.0504 |
| 4 | `ma_cross_context__parkinson_20` | 0.00857 | 0.5199 |
| 5 | `ma_geometry_ext__curv_long_10` | 0.00809 | 0.0225 |
| 6 | `ma_cross_context__adx_change_1` | 0.00680 | 0.0246 |
| 7 | `ma_cross_context__adx_slope_5` | 0.00593 | 0.0036 |
| 8 | `ma_cross_context__adx_28` | 0.00464 | 0.0343 |
| 9 | `ma_cross_context__di_minus` | 0.00398 | 0.0612 |
| 10 | `ma_geometry__prev_state_len` | 0.00362 | 0.0171 |
| 11 | `ma_geometry_ext__bars_since_px_cross_long` | 0.00272 | 0.0118 |
| 12 | `ma_cross_context__dist_high_w1` | 0.00252 | 0.0189 |
| 13 | `ma_geometry_ext__dist_curv_10` | 0.00245 | 0.0235 |
| 14 | `ma_cross_context__gap_low_w1_m1` | 0.00232 | 0.0100 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__dist_high_w1` | 2.26 ✅ |
| `ma_cross_context__adx_slope_5` | 2.22 ✅ |
| `ma_cross_context__adx_change_1` | 2.15 ✅ |
| `ma_cross_context__vol_rank_200` | 1.94 ✅ |
| `ma_cross_context__di_minus` | 1.86 ✅ |
| `ma_cross_context__adx_28` | 1.82 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.52 ✅ |
| `ma_geometry_ext__dist_curv_10` | 1.48 ✅ |
| `ma_cross_context__parkinson_20` | 1.48 ✅ |
| `ma_cross_context__atr_change_10` | 1.42 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.29 ✅ |
| `ma_geometry__prev_state_len` | 1.24 ✅ |
| `ma_geometry_ext__dist_reg_r2_10` | 1.18 ✅ |
| `ma_geometry_ext__bars_since_px_cross_long` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01696, top_mi=0.5199, max_vif=2.26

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

![joint_ma_cross_context_atr_change_10](plots/joint_ma_cross_context_atr_change_10.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_dist_reg_r2_10](plots/joint_ma_geometry_ext_dist_reg_r2_10.png)
