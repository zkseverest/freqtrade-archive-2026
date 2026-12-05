# Feature Lab: t2_dash_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 3.0, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 8, 'long': 34, 'kind': 'ema'}
**Pair:** `DASH/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **90**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_rank_200` | 0.02912 | 0.0890 |
| 2 | `ma_geometry__efficiency_20` | 0.01072 | 0.0000 |
| 3 | `ma_cross_context__vol_x_adx` | 0.01020 | 0.0370 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.00857 | 0.0120 |
| 5 | `ma_geometry__slope_short_streak` | 0.00462 | 0.0287 |
| 6 | `ma_geometry__slope_long_r2_20` | 0.00239 | 0.0358 |
| 7 | `ma_geometry__bar_range` | 0.00201 | 0.0558 |
| 8 | `ma_cross_context__dist_low_w2` | 0.00189 | 0.0627 |
| 9 | `ma_cross_context__squeeze_age` | 0.00174 | 0.0053 |
| 10 | `ma_geometry__upper_wick` | 0.00131 | 0.0276 |
| 11 | `ma_cross_context__gap_low_w1_m1` | 0.00060 | 0.0160 |
| 12 | `ma_cross_context__adx_change_1` | 0.00048 | 0.0099 |
| 13 | `ma_cross_context__di_minus` | 0.00044 | 0.0318 |
| 14 | `ma_geometry_ext__slope_rank_short_100` | 0.00026 | 0.0002 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__slope_rank_short_100` | 3.28 ✅ |
| `ma_cross_context__di_minus` | 2.34 ✅ |
| `ma_cross_context__vol_rank_200` | 2.28 ✅ |
| `ma_cross_context__vol_x_adx` | 2.12 ✅ |
| `ma_geometry__slope_short_streak` | 1.90 ✅ |
| `ma_cross_context__adx_change_1` | 1.61 ✅ |
| `ma_geometry__bar_range` | 1.47 ✅ |
| `ma_geometry__close_pos_in_bar` | 1.40 ✅ |
| `ma_cross_context__gap_low_w1_m1` | 1.39 ✅ |
| `ma_cross_context__dist_low_w2` | 1.35 ✅ |
| `ma_geometry__upper_wick` | 1.33 ✅ |
| `ma_cross_context__squeeze_age` | 1.28 ✅ |
| `ma_geometry__efficiency_20` | 1.15 ✅ |
| `ma_geometry__slope_long_r2_20` | 1.10 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02912, top_mi=0.0890, max_vif=3.28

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_efficiency_20](plots/joint_ma_geometry_efficiency_20.png)
