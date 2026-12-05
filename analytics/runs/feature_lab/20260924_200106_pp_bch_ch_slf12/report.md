# Feature Lab: pp_bch_ch_slf12

**Target:** `ma_cross_stop_survival` {'horizon': 12, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 6.0, 'short': 5, 'long': 20, 'kind': 'wma'}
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
| 1 | `ma_cross_context__parkinson_20` | 0.02413 | 0.0000 |
| 2 | `ma_cross_context__vol_x_adx` | 0.01719 | 0.0133 |
| 3 | `ma_geometry__slope_long_20` | 0.01076 | 0.0007 |
| 4 | `ma_geometry_ext__curv_long_10` | 0.00722 | 0.0227 |
| 5 | `ma_cross_context__rvol_ratio_10_50` | 0.00682 | 0.0022 |
| 6 | `ma_geometry__bar_above_long` | 0.00652 | 0.0081 |
| 7 | `ma_cross_context__dist_high_m1` | 0.00579 | 0.0179 |
| 8 | `ma_cross_context__adx_slope_5` | 0.00522 | 0.0199 |
| 9 | `ma_cross_context__adx_28` | 0.00409 | 0.0087 |
| 10 | `ma_cross_context__cusum_fill_pos_s` | 0.00349 | 0.0105 |
| 11 | `ma_geometry_ext__dist_reg_slope_10` | 0.00332 | 0.0199 |
| 12 | `ma_cross_context__range_w1` | 0.00273 | 0.0147 |
| 13 | `ma_geometry__bar_range` | 0.00260 | 0.0232 |
| 14 | `ma_cross_context__cusum_fill_pos_f` | 0.00219 | 0.0121 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__slope_long_20` | 6.63 ⚠️ |
| `ma_geometry_ext__dist_reg_slope_10` | 4.87 ✅ |
| `ma_cross_context__vol_x_adx` | 2.46 ✅ |
| `ma_geometry_ext__curv_long_10` | 2.35 ✅ |
| `ma_cross_context__adx_28` | 2.21 ✅ |
| `ma_geometry__bar_above_long` | 1.93 ✅ |
| `ma_cross_context__rvol_ratio_10_50` | 1.83 ✅ |
| `ma_cross_context__range_w1` | 1.66 ✅ |
| `ma_cross_context__cusum_fill_pos_s` | 1.52 ✅ |
| `ma_cross_context__parkinson_20` | 1.41 ✅ |
| `ma_cross_context__dist_high_m1` | 1.33 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.31 ✅ |
| `ma_geometry__bar_range` | 1.24 ✅ |
| `ma_cross_context__adx_slope_5` | 1.21 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.02413, top_mi=0.0232, max_vif=6.63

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

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)

![joint_ma_geometry_slope_long_20](plots/joint_ma_geometry_slope_long_20.png)
