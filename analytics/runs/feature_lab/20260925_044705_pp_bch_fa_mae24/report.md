# Feature Lab: pp_bch_fa_mae24

**Target:** `ma_cross_quality` {'horizon': 24, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `BCH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.04287 | 0.0463 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.00848 | 0.0065 |
| 3 | `ma_cross_context__atr_change_10` | 0.00831 | 0.0188 |
| 4 | `ma_cross_context__vol_x_adx` | 0.00709 | 0.0194 |
| 5 | `ma_geometry__slope_long_r2_20` | 0.00664 | 0.0572 |
| 6 | `ma_geometry_ext__px_vs_xlong` | 0.00552 | 0.0345 |
| 7 | `ma_cross_context__cusum_fill_pos_f` | 0.00384 | 0.0004 |
| 8 | `ma_geometry_ext__ribbon_width` | 0.00374 | 0.0185 |
| 9 | `ma_geometry__dist_lag3` | 0.00369 | 0.0071 |
| 10 | `ma_cross_context__dist_low_w1` | 0.00310 | 0.0255 |
| 11 | `ma_geometry_ext__curv_long_10` | 0.00236 | 0.0357 |
| 12 | `ma_cross_context__di_minus` | 0.00223 | 0.0091 |
| 13 | `ma_cross_context__adx_28` | 0.00211 | 0.0186 |
| 14 | `ma_geometry__dist_max_20` | 0.00210 | 0.0115 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_xlong` | 3.41 ✅ |
| `ma_geometry__dist_max_20` | 3.36 ✅ |
| `ma_cross_context__vol_x_adx` | 2.93 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.71 ✅ |
| `ma_geometry__dist_lag3` | 2.71 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.48 ✅ |
| `ma_cross_context__di_minus` | 2.38 ✅ |
| `ma_cross_context__dist_low_w1` | 2.33 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.30 ✅ |
| `ma_cross_context__adx_28` | 1.89 ✅ |
| `ma_cross_context__atr_change_10` | 1.66 ✅ |
| `ma_cross_context__parkinson_20` | 1.62 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.60 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.18 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.04287, top_mi=0.0572, max_vif=3.41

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

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
