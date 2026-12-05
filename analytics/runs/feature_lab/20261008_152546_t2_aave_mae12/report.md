# Feature Lab: t2_aave_mae12

**Target:** `ma_cross_quality` {'horizon': 12, 'mode': 'mae', 'cost_frac': 0.0012, 'clip': 8.0, 'short': 10, 'long': 50, 'kind': 'wma'}
**Pair:** `AAVE/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__adx_14` | 0.01117 | 0.0014 |
| 2 | `ma_cross_context__vol_x_adx` | 0.00859 | 0.0705 |
| 3 | `ma_cross_context__bb_width_20` | 0.00828 | 0.0367 |
| 4 | `ma_cross_context__dist_high_w2` | 0.00623 | 0.0298 |
| 5 | `ma_geometry_ext__curv_short_5` | 0.00391 | 0.0011 |
| 6 | `ma_cross_context__adx_28` | 0.00357 | 0.0554 |
| 7 | `ma_geometry__approach_gap` | 0.00260 | 0.0000 |
| 8 | `ma_cross_context__dist_high_w1` | 0.00252 | 0.0054 |
| 9 | `ma_cross_context__cusum_fill_pos_f` | 0.00125 | 0.0381 |
| 10 | `ma_cross_context__pos_in_m1` | 0.00107 | 0.0071 |
| 11 | `ma_geometry__slope_short_r2_10` | 0.00103 | 0.0256 |
| 12 | `ma_geometry__lower_wick` | 0.00086 | 0.0090 |
| 13 | `ma_cross_context__cusum_dir_agree` | 0.00075 | 0.0150 |
| 14 | `ma_geometry__slope_long_5` | 0.00064 | 0.0000 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__adx_14` | 3.90 ✅ |
| `ma_cross_context__dist_high_w2` | 2.78 ✅ |
| `ma_cross_context__adx_28` | 2.69 ✅ |
| `ma_cross_context__vol_x_adx` | 2.56 ✅ |
| `ma_cross_context__dist_high_w1` | 1.75 ✅ |
| `ma_cross_context__pos_in_m1` | 1.70 ✅ |
| `ma_geometry__slope_long_5` | 1.56 ✅ |
| `ma_geometry_ext__curv_short_5` | 1.40 ✅ |
| `ma_cross_context__bb_width_20` | 1.33 ✅ |
| `ma_geometry__slope_short_r2_10` | 1.23 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.20 ✅ |
| `ma_geometry__approach_gap` | 1.15 ✅ |
| `ma_cross_context__cusum_dir_agree` | 1.09 ✅ |
| `ma_geometry__lower_wick` | 1.05 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01117, top_mi=0.0705, max_vif=3.90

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

![joint_ma_cross_context_adx_14](plots/joint_ma_cross_context_adx_14.png)

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
