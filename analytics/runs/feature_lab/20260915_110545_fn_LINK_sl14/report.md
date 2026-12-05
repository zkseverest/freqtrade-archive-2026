# Feature Lab: fn_LINK_sl14

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 2.5, 'mode': 'margin', 'short': 10, 'long': 40, 'kind': 'sma'}
**Pair:** `LINK/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.04466 | 0.0396 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01468 | 0.0264 |
| 3 | `ma_geometry__upper_wick` | 0.01297 | 0.0550 |
| 4 | `ma_geometry__dist_min_20` | 0.01122 | 0.0000 |
| 5 | `ma_cross_context__adx_28` | 0.00877 | 0.0302 |
| 6 | `ma_cross_context__atr_change_10` | 0.00849 | 0.0344 |
| 7 | `ma_geometry_ext__ma_long_env_pos` | 0.00739 | 0.0079 |
| 8 | `ma_cross_context__cusum_bars_since_f` | 0.00712 | 0.0161 |
| 9 | `ma_geometry__efficiency_20` | 0.00639 | 0.0428 |
| 10 | `ma_geometry__lower_wick` | 0.00619 | 0.0832 |
| 11 | `ma_cross_context__bars_since_high_w1` | 0.00546 | 0.0127 |
| 12 | `ma_cross_context__adx_change_1` | 0.00499 | 0.0357 |
| 13 | `ma_geometry_ext__curv_long_10` | 0.00437 | 0.0186 |
| 14 | `ma_geometry__dist_pct_rank_200` | 0.00405 | 0.0191 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_min_20` | 2.45 ✅ |
| `ma_cross_context__vol_x_adx` | 1.91 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.68 ✅ |
| `ma_cross_context__adx_28` | 1.64 ✅ |
| `ma_cross_context__adx_change_1` | 1.62 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.50 ✅ |
| `ma_cross_context__bb_width_20` | 1.46 ✅ |
| `ma_geometry__efficiency_20` | 1.37 ✅ |
| `ma_cross_context__atr_change_10` | 1.36 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.32 ✅ |
| `ma_geometry__dist_pct_rank_200` | 1.24 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 1.21 ✅ |
| `ma_geometry__lower_wick` | 1.20 ✅ |
| `ma_geometry__upper_wick` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04466, top_mi=0.0832, max_vif=2.45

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_upper_wick](plots/joint_ma_geometry_upper_wick.png)
