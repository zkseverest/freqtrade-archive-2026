# Feature Lab: zec4_e520_mae_h36

**Target:** `ma_cross_quality` {'horizon': 36, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'ema'}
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
| 1 | `ma_cross_context__vol_rank_200` | 0.03079 | 0.0294 |
| 2 | `ma_geometry_ext__curv_short_5` | 0.01297 | 0.0202 |
| 3 | `ma_geometry__px_vs_long_pct` | 0.01012 | 0.0000 |
| 4 | `ma_cross_context__atr_ratio_7_28` | 0.00791 | 0.0169 |
| 5 | `ma_geometry__approach_gap` | 0.00639 | 0.0000 |
| 6 | `ma_cross_context__vol_x_adx` | 0.00523 | 0.0207 |
| 7 | `ma_cross_context__bb_width_20` | 0.00421 | 0.0226 |
| 8 | `ma_cross_context__atr_change_10` | 0.00222 | 0.0306 |
| 9 | `ma_geometry_ext__atr_vs_dist` | 0.00220 | 0.0285 |
| 10 | `ma_geometry_ext__mid_vs_long` | 0.00190 | 0.0000 |
| 11 | `ma_geometry__close_pos_in_bar` | 0.00111 | 0.0000 |
| 12 | `ma_geometry__lower_wick` | 0.00101 | 0.0018 |
| 13 | `ma_geometry_ext__px_vs_mid` | 0.00100 | 0.0321 |
| 14 | `ma_cross_context__expansion_age` | 0.00053 | 0.0092 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 7.80 ⚠️ |
| `ma_geometry__px_vs_long_pct` | 4.90 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 2.99 ✅ |
| `ma_cross_context__atr_change_10` | 2.96 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.55 ✅ |
| `ma_cross_context__vol_rank_200` | 2.52 ✅ |
| `ma_cross_context__vol_x_adx` | 2.27 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.25 ✅ |
| `ma_cross_context__bb_width_20` | 1.50 ✅ |
| `ma_cross_context__expansion_age` | 1.46 ✅ |
| `ma_geometry_ext__mid_vs_long` | 1.43 ✅ |
| `ma_geometry__lower_wick` | 1.37 ✅ |
| `ma_geometry_ext__atr_vs_dist` | 1.09 ✅ |
| `ma_geometry__approach_gap` | 1.07 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03079, top_mi=0.0321, max_vif=7.80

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

![joint_ma_cross_context_vol_rank_200](plots/joint_ma_cross_context_vol_rank_200.png)

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)

![joint_ma_geometry_px_vs_long_pct](plots/joint_ma_geometry_px_vs_long_pct.png)
