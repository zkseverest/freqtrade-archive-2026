# Feature Lab: pp_dot_fa_slf6

**Target:** `ma_cross_stop_survival` {'horizon': 6, 'sl_mult': 1.5, 'mode': 'sl_first', 'tp_mult': 4.0, 'short': 5, 'long': 20, 'kind': 'wma'}
**Pair:** `DOT/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__parkinson_20` | 0.00933 | 0.0017 |
| 2 | `ma_cross_context__bb_width_rank_200` | 0.00928 | 0.0146 |
| 3 | `ma_cross_context__adx_change_1` | 0.00898 | 0.0080 |
| 4 | `ma_geometry__close_pos_in_bar` | 0.00865 | 0.0094 |
| 5 | `ma_cross_context__dist_low_m1` | 0.00462 | 0.0114 |
| 6 | `ma_geometry__upper_wick` | 0.00416 | 0.0000 |
| 7 | `ma_geometry__dist_z_50` | 0.00367 | 0.0000 |
| 8 | `ma_cross_context__adx_28` | 0.00338 | 0.0123 |
| 9 | `ma_geometry__efficiency_20` | 0.00313 | 0.0246 |
| 10 | `ma_cross_context__adx_slope_5` | 0.00276 | 0.0015 |
| 11 | `ma_cross_context__atr_ratio_7_28` | 0.00265 | 0.0087 |
| 12 | `ma_geometry_ext__px_vs_mid` | 0.00240 | 0.0018 |
| 13 | `ma_cross_context__bars_since_low_w1` | 0.00216 | 0.0126 |
| 14 | `ma_cross_context__dist_low_w2` | 0.00214 | 0.0114 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry_ext__px_vs_mid` | 3.13 ✅ |
| `ma_geometry__dist_z_50` | 2.90 ✅ |
| `ma_cross_context__dist_low_w2` | 2.78 ✅ |
| `ma_geometry__close_pos_in_bar` | 2.19 ✅ |
| `ma_cross_context__dist_low_m1` | 2.19 ✅ |
| `ma_cross_context__bars_since_low_w1` | 1.78 ✅ |
| `ma_cross_context__bb_width_rank_200` | 1.68 ✅ |
| `ma_cross_context__adx_28` | 1.58 ✅ |
| `ma_cross_context__adx_change_1` | 1.38 ✅ |
| `ma_cross_context__adx_slope_5` | 1.37 ✅ |
| `ma_cross_context__parkinson_20` | 1.36 ✅ |
| `ma_geometry__upper_wick` | 1.27 ✅ |
| `ma_geometry__efficiency_20` | 1.16 ✅ |
| `ma_cross_context__atr_ratio_7_28` | 1.15 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00933, top_mi=0.0246, max_vif=3.13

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

![joint_ma_cross_context_adx_change_1](plots/joint_ma_cross_context_adx_change_1.png)

![joint_ma_cross_context_bb_width_rank_200](plots/joint_ma_cross_context_bb_width_rank_200.png)

![joint_ma_cross_context_parkinson_20](plots/joint_ma_cross_context_parkinson_20.png)
