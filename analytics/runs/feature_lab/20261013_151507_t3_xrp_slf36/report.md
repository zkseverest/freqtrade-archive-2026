# Feature Lab: t3_xrp_slf36

**Target:** `ma_cross_stop_survival` {'horizon': 36, 'sl_mult': 2.5, 'mode': 'sl_first', 'tp_mult': 5.0, 'short': 8, 'long': 34, 'kind': 'sma'}
**Pair:** `XRP/USDT:USDT` | **TF:** `2h` | **Range:** `20220101-20260101`
**Decision:** **MODEL_LAB**

## Pipeline funnel

- Raw features: **129**
- After quality filter: **127**
- After correlation prune: **95**
- After MI top-N: **60**
- After permutation importance: **14**

## Final features (ranked by permutation importance)

| # | Feature | Perm | MI |
|---|---|---|---|
| 1 | `ma_cross_context__vol_x_adx` | 0.00943 | 0.0155 |
| 2 | `ma_cross_context__cusum_fill_pos_f` | 0.00935 | 0.0023 |
| 3 | `ma_cross_context__bars_since_high_w1` | 0.00763 | 0.0312 |
| 4 | `ma_geometry_ext__bars_since_px_cross_short` | 0.00548 | 0.0341 |
| 5 | `ma_cross_context__dist_high_w1` | 0.00544 | 0.0107 |
| 6 | `ma_cross_context__cusum_align_f_s` | 0.00412 | 0.0007 |
| 7 | `ma_cross_context__cusum_bars_since_s` | 0.00305 | 0.0168 |
| 8 | `ma_geometry__dist_acc` | 0.00285 | 0.0000 |
| 9 | `ma_geometry__upper_wick` | 0.00278 | 0.0069 |
| 10 | `ma_cross_context__pos_in_m1` | 0.00238 | 0.0237 |
| 11 | `ma_geometry_ext__xlong_slope_20` | 0.00228 | 0.0181 |
| 12 | `ma_cross_context__bb_width_rank_200` | 0.00211 | 0.0480 |
| 13 | `ma_geometry__dist_std_20` | 0.00177 | 0.0000 |
| 14 | `ma_geometry_ext__ribbon_width` | 0.00160 | 0.0213 |

## VIF (multicollinearity)

| Feature | VIF |
|---|---|
| `ma_geometry__dist_std_20` | 2.61 ✅ |
| `ma_geometry_ext__ribbon_width` | 2.46 ✅ |
| `ma_cross_context__bb_width_rank_200` | 2.43 ✅ |
| `ma_cross_context__dist_high_w1` | 1.93 ✅ |
| `ma_cross_context__vol_x_adx` | 1.89 ✅ |
| `ma_cross_context__pos_in_m1` | 1.71 ✅ |
| `ma_cross_context__cusum_bars_since_s` | 1.63 ✅ |
| `ma_geometry_ext__xlong_slope_20` | 1.62 ✅ |
| `ma_geometry__dist_acc` | 1.34 ✅ |
| `ma_cross_context__bars_since_high_w1` | 1.27 ✅ |
| `ma_cross_context__cusum_fill_pos_f` | 1.19 ✅ |
| `ma_cross_context__cusum_align_f_s` | 1.11 ✅ |
| `ma_geometry_ext__bars_since_px_cross_short` | 1.11 ✅ |
| `ma_geometry__upper_wick` | 1.11 ✅ |

## Decision

**MODEL_LAB** — final=14, top_perm=0.00943, top_mi=0.0480, max_vif=2.61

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

![joint_ma_cross_context_bars_since_high_w1](plots/joint_ma_cross_context_bars_since_high_w1.png)

![joint_ma_cross_context_cusum_fill_pos_f](plots/joint_ma_cross_context_cusum_fill_pos_f.png)

![joint_ma_cross_context_vol_x_adx](plots/joint_ma_cross_context_vol_x_adx.png)
