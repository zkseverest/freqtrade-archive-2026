# Feature Lab: t3_link_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 40, 'kind': 'sma'}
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
| 1 | `ma_geometry_ext__ma_long_env_pos` | 0.02492 | 0.0067 |
| 2 | `ma_cross_context__dist_low_w1` | 0.01553 | 0.0668 |
| 3 | `ma_cross_context__adx_slope_5` | 0.01139 | 0.0241 |
| 4 | `ma_geometry__dist` | 0.00999 | 0.0000 |
| 5 | `ma_geometry_ext__curv_long_10` | 0.00879 | 0.0570 |
| 6 | `ma_cross_context__vol_rank_200` | 0.00612 | 0.0356 |
| 7 | `ma_geometry__dist_min_20` | 0.00589 | 0.0166 |
| 8 | `ma_cross_context__vol_x_adx` | 0.00449 | 0.0165 |
| 9 | `ma_geometry_ext__xlong_slope_20` | 0.00376 | 0.0496 |
| 10 | `ma_geometry__close_pos_in_bar` | 0.00328 | 0.0000 |
| 11 | `ma_geometry_ext__curv_short_5` | 0.00313 | 0.0648 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00275 | 0.0059 |
| 13 | `ma_geometry__slope_short_r2_10` | 0.00242 | 0.0374 |
| 14 | `ma_geometry__upper_wick` | 0.00194 | 0.0234 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__ma_long_env_pos` | 3.83 ✅ |
| `ma_geometry__dist` | 3.22 ✅ |
| `ma_cross_context__vol_rank_200` | 2.69 ✅ |
| `ma_geometry_ext__curv_short_5` | 2.67 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.30 ✅ |
| `ma_cross_context__vol_x_adx` | 2.30 ✅ |
| `ma_geometry__dist_min_20` | 2.28 ✅ |
| `ma_cross_context__dist_low_w1` | 2.27 ✅ |
| `ma_geometry_ext__curv_long_10` | 1.80 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.70 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.63 ✅ |
| `ma_geometry__upper_wick` | 1.34 ✅ |
| `ma_cross_context__adx_slope_5` | 1.29 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.17 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02492, top_mi=0.0668, max_vif=3.83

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

![joint_ma_cross_context_dist_low_w1](plots/joint_ma_cross_context_dist_low_w1.png)

![joint_ma_geometry_ext_ma_long_env_pos](plots/joint_ma_geometry_ext_ma_long_env_pos.png)
