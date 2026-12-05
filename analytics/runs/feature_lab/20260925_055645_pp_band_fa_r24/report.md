# Feature Lab: pp_band_fa_r24

**Target:** `ma_cross_outcome` {'horizon': 24, 'sl_mult': 1.5, 'tp_mult': 4.0, 'cost_frac': 0.0012, 'mode': 'r', 'short': 5, 'long': 20, 'kind': 'sma'}
**Pair:** `BAND/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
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
| 1 | `ma_cross_context__bb_width_20` | 0.01451 | 0.3043 |
| 2 | `ma_geometry__slope_short_10` | 0.01093 | 0.0563 |
| 3 | `ma_geometry_ext__px_above_short_frac_20` | 0.00572 | 0.0056 |
| 4 | `ma_cross_context__parkinson_20` | 0.00533 | 0.6268 |
| 5 | `ma_cross_context__adx_change_1` | 0.00479 | 0.0140 |
| 6 | `ma_cross_context__natr_14` | 0.00473 | 0.9551 |
| 7 | `ma_geometry__lower_wick` | 0.00432 | 0.0203 |
| 8 | `ma_cross_context__bb_width_rank_200` | 0.00407 | 0.0606 |
| 9 | `ma_cross_context__range_m1_over_w1` | 0.00236 | 0.0901 |
| 10 | `ma_geometry__bar_above_long` | 0.00188 | 0.0284 |
| 11 | `ma_cross_context__cusum_fill_pos_f` | 0.00173 | 0.0086 |
| 12 | `ma_cross_context__vol_rank_200` | 0.00169 | 0.1803 |
| 13 | `ma_geometry_ext__dist_curv_10` | 0.00134 | 0.0182 |
| 14 | `ma_cross_context__vol_x_adx` | 0.00116 | 0.0708 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_cross_context__natr_14` | 9.29 ⚠️ |
| `ma_cross_context__bb_width_20` | 8.04 ⚠️ |
| `ma_cross_context__parkinson_20` | 5.40 ⚠️ |
| `ma_cross_context__bb_width_rank_200` | 4.43 ✅ |
| `ma_cross_context__vol_rank_200` | 3.55 ✅ |
| `ma_geometry__bar_above_long` | 2.43 ✅ |
| `ma_geometry_ext__dist_curv_10` | 2.27 ✅ |
| `ma_cross_context__vol_x_adx` | 2.25 ✅ |
| `ma_geometry__slope_short_10` | 1.41 ✅ |
| `ma_cross_context__range_m1_over_w1` | 1.26 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.23 ✅ |
| `ma_cross_context__adx_change_1` | 1.17 ✅ |
| `ma_geometry_ext__px_above_short_frac_20` | 1.14 ✅ |
| `ma_geometry__lower_wick` | 1.14 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.01451, top_mi=0.9551, max_vif=9.29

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

![joint_ma_cross_context_bb_width_20](plots/joint_ma_cross_context_bb_width_20.png)

![joint_ma_geometry_ext_px_above_short_frac_20](plots/joint_ma_geometry_ext_px_above_short_frac_20.png)

![joint_ma_geometry_slope_short_10](plots/joint_ma_geometry_slope_short_10.png)
