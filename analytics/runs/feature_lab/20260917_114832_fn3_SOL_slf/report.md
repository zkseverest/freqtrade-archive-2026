# Feature Lab: fn3_SOL_slf

**Target:** `ma_cross_stop_survival` {'horizon': 24, 'sl_mult': 3.0, 'mode': 'sl_first', 'short': 10, 'long': 50, 'kind': 'ema', 'tp_mult': 6.0}
**Pair:** `SOL/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **89**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__pos_in_w1` | 0.02593 | 0.0309 |
| 2 | `ma_geometry_ext__curv_short_5` | 0.01914 | 0.0247 |
| 3 | `ma_geometry_ext__ribbon_width` | 0.01804 | 0.0000 |
| 4 | `ma_geometry__dist` | 0.01167 | 0.0000 |
| 5 | `ma_cross_context__adx_slope_5` | 0.01009 | 0.0347 |
| 6 | `ma_geometry__dist_z_50` | 0.00757 | 0.0025 |
| 7 | `ma_geometry__dist_lag5` | 0.00735 | 0.0000 |
| 8 | `ma_geometry__slope_short_r2_10` | 0.00584 | 0.0000 |
| 9 | `ma_cross_context__pos_in_w2` | 0.00559 | 0.0008 |
| 10 | `ma_geometry__upper_wick` | 0.00436 | 0.0044 |
| 11 | `ma_cross_context__bb_width_rank_200` | 0.00419 | 0.0027 |
| 12 | `ma_geometry__n_cross_100` | 0.00228 | 0.0185 |
| 13 | `ma_geometry__dist_min_20` | 0.00226 | 0.0071 |
| 14 | `ma_cross_context__dist_low_m1` | 0.00185 | 0.0125 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_lag5` | 9.93 ⚠️ |
| `ma_geometry_ext__curv_short_5` | 6.69 ⚠️ |
| `ma_cross_context__pos_in_w1` | 5.83 ⚠️ |
| `ma_geometry__dist_z_50` | 5.74 ⚠️ |
| `ma_geometry__dist_min_20` | 4.70 ✅ |
| `ma_geometry__dist` | 3.70 ✅ |
| `ma_cross_context__pos_in_w2` | 2.66 ✅ |
| `ma_geometry_ext__ribbon_width` | 1.69 ✅ |
| `ma_geometry__n_cross_100` | 1.48 ✅ |
| `ma_cross_context__dist_low_m1` | 1.46 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.36 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.14 ✅ |
| `ma_cross_context__adx_slope_5` | 1.13 ✅ |
| `ma_geometry__upper_wick` | 1.13 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02593, top_mi=0.0347, max_vif=9.93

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

![joint_ma_cross_context_pos_in_w1](plots/joint_ma_cross_context_pos_in_w1.png)

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)

![joint_ma_geometry_ext_ribbon_width](plots/joint_ma_geometry_ext_ribbon_width.png)
