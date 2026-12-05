# Feature Lab: t3_trx_slf36_w24

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `TRX/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20250101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **97**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_geometry__body_to_range` | 0.01295 | 0.0106 |
| 2 | `ma_geometry_ext__ma_long_env_pos` | 0.01154 | 0.0263 |
| 3 | `ma_geometry_ext__xlong_slope_20` | 0.00872 | 0.0053 |
| 4 | `ma_geometry__approach_gap` | 0.00820 | 0.0063 |
| 5 | `ma_cross_context__di_plus` | 0.00817 | 0.0027 |
| 6 | `ma_cross_context__di_ratio` | 0.00527 | 0.0209 |
| 7 | `ma_cross_context__adx_14` | 0.00487 | 0.0330 |
| 8 | `ma_geometry__slope_short_10` | 0.00435 | 0.0154 |
| 9 | `ma_cross_context__adx_slope_5` | 0.00420 | 0.0143 |
| 10 | `ma_cross_context__bb_width_20` | 0.00391 | 0.0264 |
| 11 | `ma_cross_context__vol_rank_200` | 0.00378 | 0.0017 |
| 12 | `ma_geometry__lower_wick` | 0.00323 | 0.0104 |
| 13 | `ma_geometry_ext__bars_to_cross_est` | 0.00286 | 0.0120 |
| 14 | `ma_geometry_ext__slope_rank_short_100` | 0.00229 | 0.0457 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__di_ratio` | 6.40 ⚠️ |
| `ma_cross_context__di_plus` | 4.89 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.93 ✅ |
| `ma_geometry_ext__slope_rank_short_100` | 2.08 ✅ |
| `ma_geometry__approach_gap` | 2.05 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.94 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.88 ✅ |
| `ma_cross_context__adx_14` | 1.50 ✅ |
| `ma_cross_context__vol_rank_200` | 1.49 ✅ |
| `ma_cross_context__adx_slope_5` | 1.43 ✅ |
| `ma_cross_context__bb_width_20` | 1.35 ✅ |
| `ma_geometry__lower_wick` | 1.33 ✅ |
| `ma_geometry__slope_short_10` | 1.30 ✅ |
| `ma_geometry__body_to_range` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01295, top_mi=0.0457, max_vif=6.40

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

![joint_ma_geometry_body_to_range](plots/joint_ma_geometry_body_to_range.png)

![joint_ma_geometry_ext_ma_long_env_pos](plots/joint_ma_geometry_ext_ma_long_env_pos.png)

![joint_ma_geometry_ext_xlong_slope_20](plots/joint_ma_geometry_ext_xlong_slope_20.png)
