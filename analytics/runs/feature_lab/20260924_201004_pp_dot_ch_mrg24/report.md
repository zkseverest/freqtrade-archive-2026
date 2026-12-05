# Feature Lab: pp_dot_ch_mrg24

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'margin', 'tp_mult': 5.0, 'short': 10, 'long': 50, 'kind': 'sma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__vol_rank_200` | 0.02448 | 0.0259 |
| 2 | `ma_cross_context__parkinson_20` | 0.01403 | 0.0209 |
| 3 | `ma_cross_context__atr_change_10` | 0.01251 | 0.0038 |
| 4 | `ma_cross_context__vol_x_adx` | 0.01109 | 0.0141 |
| 5 | `ma_geometry_ext__curv_short_5` | 0.01025 | 0.0097 |
| 6 | `ma_geometry__upper_wick` | 0.00941 | 0.0000 |
| 7 | `ma_geometry_ext__bars_to_cross_est` | 0.00802 | 0.0000 |
| 8 | `ma_cross_context__cusum_net_s` | 0.00712 | 0.0148 |
| 9 | `ma_geometry__body_to_range` | 0.00410 | 0.0000 |
| 10 | `ma_geometry__dist_lag5` | 0.00389 | 0.0089 |
| 11 | `ma_cross_context__di_plus` | 0.00384 | 0.0093 |
| 12 | `ma_geometry_ext__ribbon_width` | 0.00312 | 0.0000 |
| 13 | `ma_cross_context__pos_in_w2` | 0.00238 | 0.0282 |
| 14 | `ma_cross_context__adx_28` | 0.00232 | 0.0133 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_plus` | 2.93 ✅ |
| `ma_cross_context__vol_rank_200` | 2.72 ✅ |
| `ma_geometry__dist_lag5` | 2.70 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.49 ✅ |
| `ma_cross_context__vol_x_adx` | 2.32 ✅ |
| `ma_cross_context__adx_28` | 2.15 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.91 ✅ |
| `ma_cross_context__pos_in_w2` | 1.76 ✅ |
| `ma_cross_context__atr_change_10` | 1.58 ✅ |
| `ma_cross_context__parkinson_20` | 1.44 ✅ |
| `ma_cross_context__cusum_net_s` | 1.42 ✅ |
| `ma_geometry__upper_wick` | 1.40 ✅ |
| `ma_geometry__body_to_range` | 1.33 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02448, top_mi=0.0282, max_vif=2.93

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

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)
