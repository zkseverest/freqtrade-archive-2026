# Feature Lab: pp_dot_ch_r48

**Target:** `ma_cross_outcome` {'horizon': 48, 'sl_mult': 2.5, 'tp_mult': 5.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 10, 'long': 50, 'kind': 'sma'}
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
| 1 | `ma_cross_context__adx_slope_5` | 0.03203 | 0.0220 |
| 2 | `ma_geometry__lower_wick` | 0.01701 | 0.0133 |
| 3 | `ma_geometry__dist_acc` | 0.01536 | 0.0282 |
| 4 | `ma_cross_context__dist_low_w2` | 0.01483 | 0.0344 |
| 5 | `ma_geometry_ext__ribbon_order` | 0.00704 | 0.0272 |
| 6 | `ma_cross_context__cusum_bars_since_f` | 0.00564 | 0.0165 |
| 7 | `ma_geometry__slope_short_r2_10` | 0.00546 | 0.0392 |
| 8 | `ma_geometry_ext__bars_to_cross_est` | 0.00506 | 0.0214 |
| 9 | `ma_cross_context__vol_rank_200` | 0.00420 | 0.0601 |
| 10 | `ma_cross_context__atr_change_10` | 0.00371 | 0.0344 |
| 11 | `ma_geometry_ext__ma_long_env_pos` | 0.00336 | 0.0331 |
| 12 | `ma_geometry__body` | 0.00314 | 0.0074 |
| 13 | `ma_cross_context__adx_fast_slow` | 0.00260 | 0.0032 |
| 14 | `ma_cross_context__dist_low_m1` | 0.00249 | 0.0295 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__body` | 2.94 ✅ |
| `ma_geometry__dist_acc` | 2.36 ✅ |
| `ma_cross_context__dist_low_w2` | 2.33 ✅ |
| `ma_geometry_ext__ma_long_env_pos` | 2.19 ✅ |
| `ma_cross_context__dist_low_m1` | 2.18 ✅ |
| `ma_geometry_ext__ribbon_order` | 1.73 ✅ |
| `ma_cross_context__adx_fast_slow` | 1.70 ✅ |
| `ma_cross_context__atr_change_10` | 1.55 ✅ |
| `ma_cross_context__adx_slope_5` | 1.46 ✅ |
| `ma_cross_context__vol_rank_200` | 1.45 ✅ |
| `ma_cross_context__cusum_bars_since_f` | 1.14 ✅ |
| `ma_geometry__lower_wick` | 1.12 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.07 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.04 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.03203, top_mi=0.0601, max_vif=2.94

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

![joint_ma_cross_context_adx_slope_5](plots/joint_ma_cross_context_adx_slope_5.png)

![joint_ma_geometry_dist_acc](plots/joint_ma_geometry_dist_acc.png)

![joint_ma_geometry_lower_wick](plots/joint_ma_geometry_lower_wick.png)
