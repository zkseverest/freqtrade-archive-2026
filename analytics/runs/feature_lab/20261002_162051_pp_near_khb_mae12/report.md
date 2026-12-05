# Feature Lab: pp_near_khb_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 20, 'long': 100, 'kind': 'ema'}
**Pair:** `NEAR/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **86**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__bb_width_rank_200` | 0.02442 | 0.0658 |
| 2 | `ma_geometry_ext__curv_short_5` | 0.02121 | 0.0332 |
| 3 | `ma_cross_context__squeeze_age` | 0.01980 | 0.0308 |
| 4 | `ma_geometry__bar_range` | 0.01442 | 0.0000 |
| 5 | `ma_geometry__upper_wick` | 0.01180 | 0.0000 |
| 6 | `ma_geometry_ext__bars_to_cross_est` | 0.01024 | 0.0573 |
| 7 | `ma_cross_context__cusum_rate_96` | 0.01014 | 0.0812 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00888 | 0.1569 |
| 9 | `ma_cross_context__atr_change_10` | 0.00628 | 0.0910 |
| 10 | `ma_geometry__dist_z_50` | 0.00517 | 0.0369 |
| 11 | `ma_cross_context__vol_x_adx` | 0.00514 | 0.0102 |
| 12 | `ma_cross_context__adx_change_1` | 0.00344 | 0.0214 |
| 13 | `ma_cross_context__dist_low_m1` | 0.00313 | 0.0317 |
| 14 | `ma_geometry__slope_short_streak` | 0.00306 | 0.0207 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_change_1` | 3.56 ✅ |
| `ma_cross_context__adx_slope_5` | 3.34 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.92 ✅ |
| `ma_geometry__slope_short_streak` | 2.63 ✅ |
| `ma_geometry__dist_z_50` | 2.54 ✅ |
| `ma_cross_context__vol_x_adx` | 2.09 ✅ |
| `ma_cross_context__squeeze_age` | 1.64 ✅ |
| `ma_geometry__bar_range` | 1.61 ✅ |
| `ma_cross_context__dist_low_m1` | 1.53 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.37 ✅ |
| `ma_cross_context__atr_change_10` | 1.36 ✅ |
| `ma_cross_context__cusum_rate_96` | 1.26 ✅ |
| `ma_geometry__upper_wick` | 1.14 ✅ |
| `ma_geometry_ext__bars_to_cross_est` | 1.03 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02442, top_mi=0.1569, max_vif=3.56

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_squeeze_age](plots/joint_ma_cross_context_squeeze_age.png)

![joint_ma_geometry_ext_curv_short_5](plots/joint_ma_geometry_ext_curv_short_5.png)
