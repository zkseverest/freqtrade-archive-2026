# Feature Lab: pp_band_fa_tp12

**Target:** `ma_cross_outcome` {'horizon': 12, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'tp_first', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.01597 | 0.0112 |
| 2 | `ma_geometry_ext__ma_long_env_pos` | 0.01428 | 0.0054 |
| 3 | `ma_geometry__slope_short_10` | 0.00881 | 0.0148 |
| 4 | `ma_cross_context__cusum_fill_pos_s` | 0.00748 | 0.0129 |
| 5 | `ma_geometry__dist` | 0.00740 | 0.0049 |
| 6 | `ma_cross_context__adx_28` | 0.00728 | 0.0022 |
| 7 | `ma_geometry__body` | 0.00693 | 0.0000 |
| 8 | `ma_geometry_ext__bars_to_cross_est` | 0.00641 | 0.0125 |
| 9 | `ma_geometry_ext__slope_short_std_20` | 0.00639 | 0.0106 |
| 10 | `ma_geometry__prev_state_len` | 0.00530 | 0.0131 |
| 11 | `ma_cross_context__dist_low_w1` | 0.00526 | 0.0006 |
| 12 | `ma_geometry__close_pos_in_bar` | 0.00503 | 0.0000 |
| 13 | `ma_cross_context__gap_high_w1_m1` | 0.00462 | 0.0036 |
| 14 | `ma_geometry__slope_short_streak` | 0.00447 | 0.0405 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 4.11 ✅ |
| `ma_geometry__body` | 3.56 ✅ |
| `ma_geometry__dist` | 3.41 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.14 ✅ |
| `ma_geometry__slope_short_streak` | 1.86 ✅ |
| `ma_geometry__slope_short_10` | 1.77 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.64 ✅ |
| `ma_cross_context__dist_low_w1` | 1.37 ✅ |
| `ma_cross_context__parkinson_20` | 1.23 ✅ |
| `ma_geometry_ext__slope_short_std_20` | 1.21 ✅ |
| `ma_cross_context__adx_28` | 1.17 ✅ |
| `ma_geometry__prev_state_len` | 1.08 ✅ |
| `ma_cross_context__gap_high_w1_m1` | 1.07 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.01 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01597, top_mi=0.0405, max_vif=4.11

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

![joint_ma_geometry_ext_ma_long_env_pos](plots/joint_ma_geometry_ext_ma_long_env_pos.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
